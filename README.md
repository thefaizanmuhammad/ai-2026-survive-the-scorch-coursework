
# Survive the Scorch

Artificial Intelligence — Mini Project 03  
Information Technology University (ITU) | Fall 2026

## Overview

Survive the Scorch is a supervised machine learning project inspired by The Maze Runner universe. The project focuses on implementing classification algorithms from scratch to identify dangerous regions, classify survivors, and distinguish genuine radio transmissions from deceptive messages.

All algorithms are implemented using the Python standard library without external machine learning libraries.

## Team Members

| Name | Roll Number |
| --- | --- |
| Faizan Muhammad | BSCS25040 |
| Hasan Noman | BSCS25114 |

## Project Components

| Question | Component | Marks |
| --- | --- | ---: |
| Q1 | Distance Metrics and Min-Max Feature Scaling | 5 |
| Q2 | K-Nearest Neighbours (KNN) | 8 |
| Q3 | Bernoulli Naive Bayes Training | 6 |
| Q4 | Bernoulli Naive Bayes Classification | 6 |
| Report | Experimental Analysis and Evaluation | 5 |
| | Total | 30 |

## Datasets

| Dataset | Training | Validation | Testing |
| --- | ---: | ---: | ---: |
| Scorch Map | 250 | 150 | 150 |
| Flare | 450 | 150 | 150 |
| Transmissions | 600 | 200 | 200 |

- **Scorch Map:** Classification of geographical regions as safe, crank, or storm.
- **Flare:** Classification of survivors as immune, infected, or crank.
- **Transmissions:** Classification of radio messages as Right Arm or WCKD.

## Repository Structure

```text
ai-2026-survive-the-scorch-coursework/
├── data/
│   ├── flare_train.csv
│   ├── flare_validation.csv
│   ├── flare_test.csv
│   ├── scorch_map_train.csv
│   ├── scorch_map_validation.csv
│   ├── scorch_map_test.csv
│   ├── transmissions_train.txt
│   ├── transmissions_validation.txt
│   └── transmissions_test.txt
├── classifiers.py
├── classify.py
├── data.py
├── display.py
├── examples.py
├── report.pdf
├── util.py
├── .gitignore
└── README.md
```

## Getting Started

### Requirements

- Python 3
- Git
- No external Python dependencies

### Clone the Repository

```bash
git clone https://github.com/thefaizanmuhammad/ai-2026-survive-the-scorch-coursework.git
cd ai-2026-survive-the-scorch-coursework
```

### Run the Baseline Classifier

```bash
python classify.py -c majority -d flare
```

Expected baseline results:

| Metric | Accuracy |
| --- | ---: |
| Training Accuracy | 43.1% |
| Validation Accuracy | 46.7% |

### Compare classifiers on the validation set

```bash
python classify.py -c knn -d scorch_map --sweep 1,3,5,9,25
python classify.py -c nb -d transmissions --smoothing 1 --top-words 10
```

The first command compares five neighbourhood sizes on the same map. The second shows which words distinguish the transmission classes. Neither command evaluates the test split. See the [project report](report.pdf) for model selection and final results.

### Run Worked Examples

```bash
python examples.py
```

On Windows, use `py` instead of `python` if necessary.

## Development Progress

- [x] Repository initialization
- [x] Original starter code uploaded
- [x] Baseline execution verified
- [x] Q1 distance metrics and Min-Max feature scaling (worked examples and reference checks pass)
- [x] Q2 K-Nearest Neighbours (worked examples and reference checks pass)
- [x] Q3 Naive Bayes training (worked examples pass)
- [x] Q4 Naive Bayes classification (worked examples pass)
- [x] Validation and hyperparameter tuning
- [x] Final testing of the selected models
- [x] Experimental analysis
- [x] Three-page project report

## Task Division

| Team member | Assigned work | Marks |
| --- | --- | ---: |
| Hasan Noman | Q1: distance metrics and Min-Max scaling; Q2: K-Nearest Neighbours | 13 |
| Faizan Muhammad | Q3: Bernoulli Naive Bayes training; Q4: Bernoulli Naive Bayes classification | 12 |
| Both members | Experimental analysis, results review, and the 2–4 page report | 5 |

Hasan's supplied Q1–Q2 code is integrated with the completed Q3–Q4 code in `classifiers.py`. All worked examples pass, and the validation reference results match the project brief. The report includes validation-based model selection, final test results, decision maps, and analysis.

## Project Constraints

- Use only the Python standard library.
- Implement all classification algorithms from scratch.
- Preserve the original classifier interfaces.
- Follow the specified tie-breaking rules.
- Use validation datasets for hyperparameter selection.
- Reserve test datasets for final evaluation.
- Maintain original and independent coursework.

## Submission

**Deadline:** December 19, 2026 — 11:59 PM

Required submission files:

- `classifiers.py`
- `report.pdf` (2–4 pages)

Submit them together as `16_project1.zip`, following the filename specified in the project brief.

## Acknowledgements

The starter code, datasets, and project specifications were provided by the Artificial Intelligence course instructor at Information Technology University.

This repository is maintained for academic coursework purposes.
