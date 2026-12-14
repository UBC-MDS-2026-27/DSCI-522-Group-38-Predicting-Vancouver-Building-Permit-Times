# DSCI 522 — Predicting Vancouver Building Permit Processing Times

**Team 38:** Patrick Li Pascal, Yuvraj Singh Walia, Louise Izere, Jiyuan Wang  
**Course:** UBC Master of Data Science — DSCI 522: Data Science Workflows

## About

How accurately can we estimate the number of calendar days between the creation of a Vancouver building permit number and first issuance using recorded permit characteristics? We investigate this question using the [City of Vancouver's Issued Building Permits dataset](https://opendata.vancouver.ca/explore/dataset/issued-building-permits/). Each record represents an issued permit. The analysis uses project value, type of work, permit category, property use, and geographic local area to predict `PermitElapsedDays`.

We compare ordinary linear regression with a dummy regressor that predicts the training-set mean. Our evaluation uses an 80/20 train/test split and five-fold cross-validation on the training data. Feature imputation, scaling, and one-hot encoding are fitted within the training pipelines to reduce the risk of data leakage.

On the dataset snapshot included in this repository, the linear regression model achieved a **test mean absolute error (MAE) of 70.76 days**, **root mean squared error (RMSE) of 120.75 days**, and **R² of 0.324**. Relative to the dummy baseline, this reduced MAE by approximately 31.0% and RMSE by 17.8%. Nevertheless, large errors remain for unusually long permit processing times. The dataset contains only issued permits, so the results do not describe unresolved applications; this exploratory model is not a production-ready estimate of an applicant's wait time.

In practical terms, the model's predictions were about 71 days away from the observed processing times on average. Permit characteristics improved predictions compared with using the historical mean alone, but the remaining error is large enough to limit the model's usefulness for planning an individual project.

## Report

The published report is available on [our GitHub Pages site](https://ubc-mds-2026-27.github.io/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/). The source is [`analysis/permit-processing-time-prediction.qmd`](analysis/permit-processing-time-prediction.qmd), and the rendered report is also retained at [`analysis/permit-processing-time-prediction.html`](analysis/permit-processing-time-prediction.html). A self-contained copy is published as [`docs/index.html`](docs/index.html).

## Usage

We run this project inside a Docker container so that everyone uses the same installed tools and Python package versions. The Docker image is built from the repository's [`Dockerfile`](Dockerfile) and published on [Docker Hub](https://hub.docker.com/r/jiyuanwang/dsci-522-group-38). You do not need to install Python, `uv`, Quarto, or project packages separately on your own computer.

### Setup

Install and start [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or an equivalent Docker installation) and install Git. Then clone the repository and move to its root directory:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times.git
cd DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times
```

All subsequent commands should be run from the repository root in a terminal with Docker available. The commands are intended for macOS, Linux, or Git Bash on Windows.

### 1. Prepare an SSH key

The Docker Compose configuration mounts an SSH public key so that contributors can connect to the container with Positron. If you do not already have a key at `~/.ssh/id_ed25519.pub`, create one by running:

```bash
ssh-keygen -t ed25519
```

Press Enter to accept the default filename and follow the prompts. Check that the public key exists **before** starting the container. If the key is missing, Docker can create a directory at the expected file path, which prevents SSH from working later. If you use a different public-key filename, adjust the key path in `docker-compose.yml` accordingly.

The container also uses your Git settings.
Check that Git knows your name:

``` bash
git config --global user.name
```

If it prints nothing, set your name and email:

``` bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

If you skip this step and have no Git settings yet,
Docker makes a *folder* named `~/.gitconfig` instead,
and Git can't save your settings until you delete that folder.

### 2. Download the container image

With Docker running, download the version-pinned image specified in [`docker-compose.yml`](docker-compose.yml):

```bash
docker compose pull
```

This downloads the image for your computer's architecture. The Compose file specifies a `sha-` tag rather than `latest`, so the environment is associated with a particular image build.

### 3. Run the analysis

A `Makefile` runs the entire analysis with one command inside the container:

```bash
docker compose run --rm analysis-env make all
```

This downloads the Vancouver building permits dataset if it is not already available (so you need an internet connection for the initial download), validates and prepares the data, splits it into training and test sets, performs exploratory data analysis, generates figures, fits and evaluates the regression model, and renders the Quarto report to `analysis/permit-processing-time-prediction.html`. The project folder is mounted into the container, so the HTML file also appears in your local repository. Open it in a web browser to view the report.

Finally, it publishes the report by copying the file to `docs/`, which GitHub Pages serves.

Because of `--rm`, the container is automatically removed when the command finishes, so there is nothing to stop afterwards.

Make only reruns the steps whose input data or scripts have changed. If you run `make all` again without changing anything, it reports that there is nothing to be done. For example, if you edit `scripts/exploratory_analysis.py`, Make reruns the affected figure-generation step, then renders and publishes the updated report.

### 4. Start again from scratch

To delete the generated data, results, figures, and rendered reports, run:

```bash
docker compose run --rm analysis-env make clean
```

Then, run `make all` again to execute the entire analysis from scratch.

`make clean` keeps the published report in `docs/`, which the next `make all` replaces.

### 5. Run the tests

The helper functions in `src/` used by the project scripts are tested with `pytest`.

To run the tests inside the container, from the root of the repository, run:

```bash
docker compose run --rm analysis-env uv run python -m pytest
```

Each test file in `tests/` contains tests for the corresponding functions in `src/`.

## Contributing

If you want to change the analysis, add dependencies, work in Positron over SSH, or update the GitHub Pages report, follow [`CONTRIBUTING.md`](CONTRIBUTING.md). That guide explains the development workflow; this README covers running the analysis.

## Dependencies and project layout

The image installs Python packages from [`pyproject.toml`](pyproject.toml) with exact versions recorded in [`uv.lock`](uv.lock), alongside the project Python version in [`.python-version`](.python-version). [`Dockerfile`](Dockerfile) defines the image and [`docker-compose.yml`](docker-compose.yml) identifies the published image and mounts the working directory.

The raw dataset snapshot is stored at `data/raw/raw_data.csv`.
The cleaning script writes `data/processed/permits_train.csv` and
`data/processed/permits_test.csv`. The analysis scripts save figures
in `results/figures/` and tables in `results/tables/`. The report source
and rendered HTML are in `analysis/`. The published website uses
`docs/index.html`.

## Limitations

`PermitElapsedDays` measures elapsed calendar days between permit-number creation and first issuance, not necessarily every applicant's full waiting time. The source omits unresolved permits, some predictors may not be available at the moment of application, and random hold-out performance on historical records does not establish future-period performance. See the report's Discussion for more details.

## Generative AI use

The team used OpenAI's ChatGPT to support analysis design, Python and Quarto troubleshooting, checking statistical interpretations, and revising explanatory text. Examples of representative prompts include: “How can I avoid data leakage in a scikit-learn preprocessing pipeline?”, “Why does the Quarto report fail with the freshly downloaded dataset?”, and “Help improve this interpretation of regression errors without changing its meaning.” Team members reviewed the AI suggestions and remain responsible for the submitted code, analysis, sources, and writing. Additional disclosure appears in the report where relevant.

## Licenses

The source code is licensed under the MIT License. The original analysis report and its visualizations are licensed under the Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0). See [`LICENSE.md`](LICENSE.md) for details. The City of Vancouver dataset is distributed under the [Open Government Licence – Vancouver](https://opendata.vancouver.ca/pages/licence/).
