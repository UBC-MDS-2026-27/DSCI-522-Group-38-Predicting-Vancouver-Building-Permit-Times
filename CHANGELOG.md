# Changelog

## Milestone 4 — fixes from earlier feedback

### TA feedback — Milestone 1

- **License names were missing from the README.** Named the MIT and
  CC BY-NC-ND 4.0 licenses and clarified the dataset's license.
  [README evidence](README.md#licenses)
- **The README needed a high-level interpretation.** Explained the practical
  meaning of the held-out error and its implications for project planning.
  [README evidence](README.md#about)
- **The AI-use statement needed more detail.** Linked the documented AI use
  to specific project tasks and described how the team checked the outputs.
  [README evidence](README.md#generative-ai-use)
- **The limitations needed to connect to the data and research question.**
  Explained how issued-only records and the definition of `PermitElapsedDays`
  limit what the model can say about applicant wait times.
  [Discussion evidence](analysis/permit-processing-time-prediction.qmd)
- **Key references were missing.** Added and cited sources for the data
  validation and feature preprocessing used in the analysis.
  [Report evidence](analysis/permit-processing-time-prediction.qmd)
- **The Milestone 1 release name differed from the instructions.** Updated
  the release title to `0.0.1`. [Release](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/releases/tag/0.0.1)

### TA feedback — Milestone 2

- **The GitHub Pages report URL needed correction.** Verified that the README
  and the repository About section link to the published report.
  [Published report](https://ubc-mds-2026-27.github.io/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/)
- **The Spearman table lacked a caption and in-text reference.** Added a
  numbered caption and a Quarto cross-reference. Peer 2 also reported this.
  [Report PR #67](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/pull/67)
- **CONTRIBUTING lacked Positron SSH instructions.** Documented how to start
  the container, connect to it, open `/workspace`, and select its Python.
  [CONTRIBUTING evidence](CONTRIBUTING.md#work-in-the-docker-container-with-positron)

### Peer-review feedback

- **Peer 1 — obsolete processed CSV.** Removed `model_input.csv` from Git
  and ignored generated files under `data/processed/`. [Fix: PR #77](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/pull/77)
- **Peer 1 — uncited model references.** Cited `DummyRegressor` and
  `OneHotEncoder` in the report and removed the unused MondayPermits
  reference. [Fix: PR #67](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/pull/67)
- **Peer 2, item 3 — small report fixes.** Added the Spearman caption and
  reference, corrected table indexes and count formatting, and replaced
  hard-coded results in the narrative with computed values. [Fix: PR #67](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/pull/67)
- **Peer 4, item 2 — report AI-use note.** Replaced template instructions
  with a description consistent with the team's README disclosure.
  [Fix: PR #76](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/pull/76)