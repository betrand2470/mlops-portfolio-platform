# MLOps Portfolio Platform

A production-style mono-repo for building an end-to-end MLOps platform.

## Project Goals

This repository is designed to demonstrate real-world MLOps engineering skills, including:

- configuration-driven ML pipelines
- modular preprocessing, training, and evaluation
- experiment tracking with MLflow
- artifact management
- CI/CD readiness
- future support for orchestration, deployment, monitoring, and retraining

## Repository Structure

mlops-portfolio-platform/
├── README.md
├── .gitignore
├── requirements.txt
├── pyproject.toml
├── Makefile
├── .env.example
├── configs/
│ ├── base.yaml
│ ├── dev.yaml
│ └── prod.yaml
├── data/
│ ├── raw/
│ ├── processed/
│ └── external/
├── docs/
│ ├── architecture.md
│ └── decisions.md
├── notebooks/
│ └── 01_eda_customer_churn.ipynb
├── artifacts/
│ ├── models/
│ ├── reports/
│ └── plots/
├── mlruns/
├── scripts/
│ ├── run_train.py
│ ├── run_evaluate.py
│ └── run_pipeline.py
├── src/
│ └── mlops_platform/
│ ├── **init**.py
│ ├── logger.py
│ ├── config.py
│ ├── paths.py
│ ├── exceptions.py
│ ├── pipeline/
│ │ ├── **init**.py
│ │ ├── ingest.py
│ │ ├── preprocess.py
│ │ ├── train.py
│ │ ├── evaluate.py
│ │ └── predict.py
│ ├── models/
│ │ ├── **init**.py
│ │ └── trainer.py
│ ├── features/
│ │ ├── **init**.py
│ │ └── build_features.py
│ ├── tracking/
│ │ ├── **init**.py
│ │ └── mlflow_tracker.py
│ ├── utils/
│ │ ├── **init**.py
│ │ ├── io.py
│ │ └── validation.py
│ └── schemas/
│ ├── **init**.py
│ └── training.py
├── tests/
│ ├── test_config.py
│ ├── test_preprocess.py
│ ├── test_train.py
│ └── test_evaluate.py
└── docker/
└── Dockerfile
