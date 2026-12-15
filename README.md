# DSCI 522 — Predicting Vancouver Building Permit Processing Times

**Team 38:** Patrick Li Pascal, Yuvraj Singh Walia, Louise Izere, Jiyuan Wang  
**Course:** UBC Master of Data Science — DSCI 522: Data Science Workflows

## About

How accurately can we estimate the number of calendar days between the creation of a Vancouver building permit number and first issuance using recorded permit characteristics? We investigate this question using the [City of Vancouver's Issued Building Permits dataset](https://opendata.vancouver.ca/explore/dataset/issued-building-permits/). Each record represents an issued permit. The analysis uses project value, type of work, permit category, property use, and geographic local area to predict `PermitElapsedDays`.

We compare ordinary linear regression with a dummy regressor that predicts the training-set mean. Our evaluation uses an 80/20 train/test split and five-fold cross-validation on the training data. Feature imputation, scaling, and one-hot encoding are fitted within the training pipelines to reduce the risk of data leakage.

On the dataset snapshot included in this repository, the linear regression model achieved a **test mean absolute error (MAE) of 70.76 days**, **root mean squared error (RMSE) of 120.75 days**, and **R² of 0.324**. Relative to the dummy baseline, this reduced MAE by approximately 31.0% and RMSE by 17.8%. Nevertheless, large errors remain for unusually long permit processing times. The dataset contains only issued permits, so the results do not describe unresolved applications; this exploratory model is not a production-ready estimate of an applicant's wait time.

In practical terms, the model's predictions were about 71 days away from the observed processing times on average. Permit characteristics improved predictions compared with using the historical mean alone, but the remaining error is large enough to limit the model's usefulness for planning an individual project.

## Report

Once deployed, the project website is available through GitHub Pages at:

**[Vancouver Building Permit Processing Times — Project Website](https://ubc-mds-2026-27.github.io/dsci522-team-38/)**

The report is available in both formats:

- [HTML report](https://ubc-mds-2026-27.github.io/dsci522-team-38/analysis/permit-processing-time-prediction.html)
- [PDF report](https://ubc-mds-2026-27.github.io/dsci522-team-38/analysis/permit-processing-time-prediction.pdf)

The website also includes a homepage based on this README and an About page introducing the team.

## Usage

We run this project inside a Docker container so that everyone uses the same installed tools and Python package versions. The Docker image is defined by the repository's [Dockerfile](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/Dockerfile) and published on [Docker Hub](https://hub.docker.com/r/jiyuanwang/dsci-522-group-38). You do not need to install Python, `uv`, Quarto, or project packages separately on your computer.

### Setup

Install and start [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or an equivalent Docker installation) and install Git. Then clone the repository and move to its root directory:

```bash
git clone https://github.com/UBC-MDS-2026-27/dsci522-team-38.git
cd dsci522-team-38
```

All subsequent commands should be run from the repository root in a terminal with Docker available. The commands are intended for macOS, Linux, or Git Bash on Windows.

### 1. Prepare an SSH key

The Docker Compose configuration mounts an SSH public key so that contributors can connect to the container with Positron. If you do not already have a key at `~/.ssh/id_ed25519.pub`, create one by running:

```bash
ssh-keygen -t ed25519
```

Press Enter to accept the default filename and follow the prompts. Check that the public key exists **before** starting the container. If the key is missing, Docker can create a directory at the expected file path, which prevents SSH from working later. If you use a different public-key filename, adjust the key path in [`docker-compose.yml`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/docker-compose.yml) accordingly.

The container also uses your Git settings. Check that Git knows your name:

```bash
git config --global user.name
```

If it prints nothing, set your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

If you skip this step and have no Git settings yet, Docker may create a **directory** named `~/.gitconfig` instead, and Git cannot save settings until you correct that path.

### 2. Download the container image

With Docker running, download the version-pinned image specified in [`docker-compose.yml`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/docker-compose.yml):

```bash
docker compose pull
```

This downloads the image for your computer's architecture. The Compose file specifies a `sha-` tag rather than `latest`, so the environment is associated with a particular image build.

### 3. Run the analysis and build the website

The project's [`Makefile`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/Makefile) reproduces the full pipeline with one command inside the container:

```bash
docker compose run --rm analysis-env make all
```

This command downloads the Vancouver building permits dataset if it is not already available (an internet connection is needed for the initial download), validates and prepares the data, creates the training and test sets, performs exploratory data analysis, generates figures and tables, and fits and evaluates the regression model.

It then renders the **complete Quarto website** into `docs/`, including the homepage, About page, and the report in both HTML and PDF formats:

```text
docs/
├── index.html
├── about.html
├── .nojekyll
└── analysis/
    ├── permit-processing-time-prediction.html
    └── permit-processing-time-prediction.pdf
```

The project folder is mounted into the container, so the generated files also appear in your local repository. Open `docs/index.html` in a web browser to inspect the website. GitHub Pages serves the committed `docs/` directory from the `main` branch.

Because of `--rm`, the container is automatically removed when the command finishes, so there is nothing to stop afterwards.

Make uses file dependencies to rerun only the steps affected by changes. For example, modifying `scripts/exploratory_analysis.py` triggers regeneration of the relevant figures and tables followed by a website rebuild. Changing the README or Quarto source also triggers website rendering.

### 4. Start again from scratch

To remove the generated training and test datasets, analysis figures and tables, and the complete published website directory, run:

```bash
docker compose run --rm analysis-env make clean
```

Then rebuild everything:

```bash
docker compose run --rm analysis-env make all
```

**`make clean` removes `docs/`**, which the next `make all` regenerates. It does not remove the existing raw data snapshot in `data/raw/raw_data.csv`.

### 5. Run the tests

The helper functions in `src/` used by the project scripts are tested with `pytest`.

To run the tests inside the container, from the root of the repository, run:

```bash
docker compose run --rm analysis-env uv run python -m pytest
```

Each test file in `tests/` contains tests for the corresponding functions in `src/`.

## Contributing

If you want to change the analysis, add dependencies, work in Positron over SSH, or update the project website, follow [CONTRIBUTING.md](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/CONTRIBUTING.md). That guide explains the development workflow; this README covers running the analysis and building the website.

## Dependencies and project layout

The image installs Python packages from [`pyproject.toml`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/pyproject.toml), with exact versions recorded in [`uv.lock`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/uv.lock), alongside the project Python version in [`.python-version`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/.python-version). The [Dockerfile](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/Dockerfile) defines the image and [`docker-compose.yml`](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/docker-compose.yml) identifies the published image and mounts the working directory.

The raw dataset snapshot is stored at `data/raw/raw_data.csv`. The cleaning script writes `data/processed/permits_train.csv` and `data/processed/permits_test.csv`. The analysis scripts save figures in `results/figures/` and tables in `results/tables/`. The report source is `analysis/permit-processing-time-prediction.qmd`; the generated report is published in HTML and PDF inside `docs/analysis/`. The Quarto project configuration, `_quarto.yml`, defines the website pages, navigation bar, and output directory.

## Limitations

`PermitElapsedDays` measures elapsed calendar days between permit-number creation and first issuance, not necessarily every applicant's full waiting time. The source omits unresolved permits, some predictors may not be available at the moment of application, and random hold-out performance on historical records does not establish future-period performance. See the report's Discussion for more details.

## Generative AI use

The team used OpenAI's ChatGPT to support analysis design, Python and Quarto troubleshooting, checking statistical interpretations, and revising explanatory text. Examples of representative prompts include: “How can I avoid data leakage in a scikit-learn preprocessing pipeline?”, “Why does the Quarto report fail with the freshly downloaded dataset?”, and “Help improve this interpretation of regression errors without changing its meaning.” Team members reviewed the AI suggestions and remain responsible for the submitted code, analysis, sources, and writing. Additional disclosure appears in the report where relevant.

## Licenses

The source code is licensed under the MIT License. The original analysis report and its visualizations are licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0). See [LICENSE.md](https://github.com/UBC-MDS-2026-27/dsci522-team-38/blob/main/LICENSE.md) for details. The City of Vancouver dataset is distributed under the [Open Government Licence – Vancouver](https://opendata.vancouver.ca/pages/licence/).