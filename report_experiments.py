"""Reproduce the validation selection and final measurements for the report.

Run after classifiers.py is complete. This script uses only the standard library.
It writes results to tmp/pdfs/results.json; the test splits are loaded only after
validation has selected all settings.
"""

import json
import math
import os
import time

import classifiers
import data
import display


K_VALUES = list(range(1, 100))
SMOOTHING = (0.01, 0.1, 1.0, 10.0)


def accuracy(predicted, actual):
    return sum(a == b for a, b in zip(predicted, actual)) / len(actual)


def knn_curve(train_x, train_y, query_x, query_y, distance):
    correct = [0] * len(K_VALUES)
    for datum, actual in zip(query_x, query_y):
        ranked = sorted((distance(datum, row), i) for i, row in enumerate(train_x))
        votes = {}
        first = {}
        for rank, (_, index) in enumerate(ranked[:max(K_VALUES)]):
            label = train_y[index]
            votes[label] = votes.get(label, 0) + 1
            first.setdefault(label, rank)
            chosen = max(votes, key=lambda item: (votes[item], -first[item]))
            correct[rank] += chosen == actual
    return [count / len(query_y) for count in correct]


def timed_accuracy(model, train_x, train_y, val_x, val_y, test_x, test_y):
    model.train(train_x, train_y)
    start = time.perf_counter()
    validation_predictions = model.classifyAll(val_x)
    elapsed = time.perf_counter() - start
    return {
        'train': accuracy(model.classifyAll(train_x), train_y),
        'validation': accuracy(validation_predictions, val_y),
        'test': accuracy(model.classifyAll(test_x), test_y),
        'ms_per_validation': 1000 * elapsed / len(val_x),
    }


def main():
    results = {'curves': {}, 'selected': {}, 'baseline': {}, 'smoothing': {}}
    selected_data = {}

    # Choose all numeric settings using training and validation only.
    for name in ('scorch_map', 'flare'):
        _, raw_train_x, train_y = data.load(name, 'train')
        _, raw_val_x, val_y = data.load(name, 'validation')
        configs = []
        for scaled in (False, True) if name == 'flare' else (False,):
            if scaled:
                scaler = classifiers.MinMaxScaler().fit(raw_train_x)
                train_x = scaler.transform(raw_train_x)
                val_x = scaler.transform(raw_val_x)
            else:
                scaler = None
                train_x, val_x = raw_train_x, raw_val_x
            for distance_name, distance in (
                ('euclidean', classifiers.euclideanDistance),
                ('manhattan', classifiers.manhattanDistance),
            ):
                train_curve = knn_curve(train_x, train_y, train_x, train_y, distance)
                val_curve = knn_curve(train_x, train_y, val_x, val_y, distance)
                key = f'{name}:{distance_name}:{"scaled" if scaled else "raw"}'
                results['curves'][key] = {'train': train_curve, 'validation': val_curve}
                for k in K_VALUES:
                    configs.append((val_curve[k - 1], -k, not scaled, distance_name,
                                    k, scaled, distance, scaler, train_x, val_x))
        best = max(configs, key=lambda row: row[:4])
        _, _, _, distance_name, k, scaled, distance, scaler, train_x, val_x = best
        results['selected'][name] = {'k': k, 'distance': distance_name, 'scaled': scaled}
        selected_data[name] = (raw_train_x, train_y, raw_val_x, val_y,
                               train_x, val_x, distance, scaler)

    # Select smoothing from the validation split only.
    _, train_messages, train_labels = data.load('transmissions', 'train')
    _, val_messages, val_labels = data.load('transmissions', 'validation')
    train_docs = [message.split() for message in train_messages]
    val_docs = [message.split() for message in val_messages]
    for smoothing in SMOOTHING:
        model = classifiers.NaiveBayesClassifier(smoothing)
        model.train(train_docs, train_labels)
        results['smoothing'][str(smoothing)] = {
            'train': accuracy(model.classifyAll(train_docs), train_labels),
            'validation': accuracy(model.classifyAll(val_docs), val_labels),
        }
    chosen_smoothing = max(SMOOTHING,
                           key=lambda value: (results['smoothing'][str(value)]['validation'], -value))
    results['selected']['transmissions'] = {'smoothing': chosen_smoothing}

    # Final evaluation: each test split is first opened here, after selection.
    for name in ('scorch_map', 'flare'):
        (raw_train_x, train_y, raw_val_x, val_y,
         train_x, val_x, distance, scaler) = selected_data[name]
        _, raw_test_x, test_y = data.load(name, 'test')
        test_x = scaler.transform(raw_test_x) if scaler else raw_test_x
        baseline = classifiers.MajorityClassifier()
        results['baseline'][name] = timed_accuracy(
            baseline, train_x, train_y, val_x, val_y, test_x, test_y)
        model = classifiers.KNNClassifier(results['selected'][name]['k'], distance)
        results['selected'][name]['metrics'] = timed_accuracy(
            model, train_x, train_y, val_x, val_y, test_x, test_y)

    _, test_messages, test_labels = data.load('transmissions', 'test')
    test_docs = [message.split() for message in test_messages]
    baseline = classifiers.MajorityClassifier()
    results['baseline']['transmissions'] = timed_accuracy(
        baseline, train_docs, train_labels, val_docs, val_labels, test_docs, test_labels)
    model = classifiers.NaiveBayesClassifier(chosen_smoothing)
    results['selected']['transmissions']['metrics'] = timed_accuracy(
        model, train_docs, train_labels, val_docs, val_labels, test_docs, test_labels)

    top_words = {}
    for label in model.labels:
        other = next(item for item in model.labels if item != label)
        top_words[label] = sorted(model.vocabulary,
                                  key=lambda token: (-model.likelihood(token, label)
                                                     / model.likelihood(token, other), token))[:8]
    results['top_words'] = top_words

    # Maps for the required fixed k values, using unscaled Euclidean distance.
    raw_train_x, train_y = selected_data['scorch_map'][:2]
    results['maps'] = {}
    for k in (1, 5, 25, 99):
        model = classifiers.KNNClassifier(k)
        model.train(raw_train_x, train_y)
        results['maps'][str(k)] = display.predictGrid(model)
    results['map_points'] = list(zip(raw_train_x, train_y))

    os.makedirs('tmp/pdfs', exist_ok=True)
    with open('tmp/pdfs/results.json', 'w', encoding='utf-8') as output:
        json.dump(results, output, indent=2)
    print(json.dumps({'selected': results['selected'], 'baseline': results['baseline'],
                      'smoothing': results['smoothing'], 'top_words': top_words}, indent=2))


if __name__ == '__main__':
    main()
