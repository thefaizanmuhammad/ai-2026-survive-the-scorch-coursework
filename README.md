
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

### Run Worked Examples

```bash
python examples.py
```

On Windows, use `py` instead of `python` if necessary.

## Development Progress

- [x] Repository initialization
- [x] Original starter code uploaded
- [x] Baseline execution verified
- [ ] Distance metrics
- [ ] Min-Max feature scaling
- [ ] K-Nearest Neighbours
- [ ] Naive Bayes training
- [ ] Naive Bayes classification
- [ ] Validation and hyperparameter tuning
- [ ] Final testing
- [ ] Experimental analysis
- [ ] Project report

## Collaboration

Task distribution will be finalized jointly by both team members before implementation begins.

Development will follow a branch-based Git workflow with meaningful commits and review before merging changes into the main branch.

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

## Acknowledgements

The starter code, datasets, and project specifications were provided by the Artificial Intelligence course instructor at Information Technology University.

This repository is maintained for academic coursework purposes.
