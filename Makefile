.PHONY: setup check fixture live demo

setup:
	uv sync --frozen

check:
	uv run --frozen python -m unittest discover -s tests -v

fixture:
	uv run --frozen python run.py --mode fixture

live:
	uv run --frozen python run.py --mode live

demo:
	uv run --frozen python run.py --mode fixture --open
