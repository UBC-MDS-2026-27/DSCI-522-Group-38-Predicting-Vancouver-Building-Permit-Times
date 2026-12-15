# Team 38 — reproducible Vancouver permit analysis.
# Run from the repository root INSIDE the Docker container:
#   docker compose run --rm analysis-env make all
# GNU Make 4.3+ is needed for grouped targets (&:).

.DEFAULT_GOAL := all

PYTHON := uv run --locked python
QUARTO := uv run --locked quarto
DATA_URL := https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/issued-building-permits/exports/csv?lang=en&timezone=America%2FVancouver

RAW := data/raw/raw_data.csv
TRAIN := data/processed/permits_train.csv
TEST := data/processed/permits_test.csv

EDA_FIGURES := results/figures/duration_histogram.png \
               results/figures/worktype_boxplot.png \
               results/figures/project_value_scatter.png
EDA_TABLES := results/tables/duration_summary.csv \
              results/tables/project_value_correlation.csv

MODEL_FIGURES := results/figures/residuals.png \
                 results/figures/actual_vs_predicted.png
MODEL_TABLES := results/tables/cv_results.csv \
                results/tables/test_results.csv \
                results/tables/prediction_diagnostics.csv

ARTIFACTS := $(EDA_FIGURES) $(EDA_TABLES) $(MODEL_FIGURES) $(MODEL_TABLES)

.PHONY: all clean publish

# Reproduce the complete pipeline, including the Quarto website.
all: publish

# Download only when raw data is absent. Existing snapshots are intentionally
# retained by download_data.py; depending on its mtime would force repeated runs.
$(RAW):
	$(PYTHON) scripts/download_data.py --url '$(DATA_URL)' --write-to data/raw

# Validate once and produce BOTH partitions from the same random split.
$(TRAIN) $(TEST) &: $(RAW) scripts/validate_split_data.py src/validate_category_coverage.py
	$(PYTHON) scripts/validate_split_data.py --input-file $(RAW) --output-dir data/processed --test-size 0.20 --seed 42

# EDA is performed on the training partition only; outputs are built together.
$(EDA_FIGURES) $(EDA_TABLES) &: $(TRAIN) scripts/exploratory_analysis.py
	$(PYTHON) scripts/exploratory_analysis.py --input-file $(TRAIN) --output-dir results --seed 42

# Train on the training set; use test data only for final evaluation.
$(MODEL_FIGURES) $(MODEL_TABLES) &: $(TRAIN) $(TEST) scripts/train_evaluate.py src/calculate_regression_metrics.py src/prediction_diagnostics.py
	$(PYTHON) scripts/train_evaluate.py --train-file $(TRAIN) --test-file $(TEST) --output-dir results --seed 42


# Publish the complete Quarto website.
.DELETE_ON_ERROR:

publish: docs/index.html

docs/index.html: _quarto.yml index.qmd about.qmd README.md \
                 analysis/permit-processing-time-prediction.qmd \
                 analysis/references.bib $(ARTIFACTS)
	$(QUARTO) render

# Remove all generated outputs, including the website.
clean:
	rm -f $(TRAIN) $(TEST)
	rm -f analysis/permit-processing-time-prediction.html
	rm -f analysis/permit-processing-time-prediction.pdf
	rm -rf results/figures results/tables docs