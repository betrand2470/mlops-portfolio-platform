install:
	pip install -r requirements.txt

test:
	pytest tests -v

train:
	python scripts/run_train.py --config configs/dev.yaml

evaluate:
	python scripts/run_evaluate.py --config configs/dev.yaml

pipeline:
	python scripts/run_pipeline.py --config configs/dev.yaml