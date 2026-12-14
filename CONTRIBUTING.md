# Contributing

We welcome bug reports, suggestions, documentation improvements, and analysis contributions to the DSCI 522 Team 38 project. Please follow our [Code of Conduct](CODE_OF_CONDUCT.md) when participating.

## Submit a contribution

1. Discuss the change in a GitHub issue and agree on its scope before starting substantial work.
2. Create a branch in this repository with a meaningful name, such as `fix-data-download` or `improve-readme`. Do not commit directly to `main`. If you do not have write access, open an issue to discuss how to contribute.
3. Keep the change focused and use clear commit messages. Commit and push progress whenever you work on the project.
4. Check your work. For code changes, run relevant checks or tests. For analysis changes, render the Quarto report and check the results. Proofread documentation and check its links. Follow the environment instructions in the [README](README.md); raise an issue if instructions are missing or unclear.
5. Open a pull request that links to the issue and explains what changed, why, and how you checked it. Disclose any AI assistance.
6. Request a review from another team member and address their feedback. A human teammate must review and approve the change before a human merges it. Team members are expected to review pull requests within 24 hours of creation.

## Use of generative AI

Tools such as ChatGPT, Codex, or Copilot may help explain code, suggest fixes, draft documentation, and double-check code.

Contributors remain responsible for understanding and verifying everything they submit, including code, written claims, and references.

Disclose the tool and how it was used in the pull request description. Record project AI use and example prompts in the README. Any additional uses must be agreed upon by the team and documented in this file.

Humans must open GitHub issues and pull requests, make final review decisions, and merge changes. AI agents must not perform these actions.

ChatGPT Codex was used to structure CONTRIBUTING.md given the content and sections by a team member.

## Work in the Docker container with Positron

1. Complete the Docker and SSH key setup in the [README](README.md#setup).
   From the project root, run:

   ```bash
   docker compose pull
   docker compose up -d
   docker compose ps
   ```

2. In Positron, open the Command Palette and run **Remote SSH: Show Remote
   Menu**. Select **Connect to Host**, enter `root@localhost:2222`, and
   choose **Linux** if prompted.
3. In the remote window, open the `/workspace` folder.
4. Use **Python: Select Interpreter** and select `/opt/venv/bin/python`.
   In the Positron console, run `import sys; print(sys.executable)` to
   confirm the interpreter path.
5. When finished, close the remote Positron window and run
   `docker compose down` from the project root on your computer.

## Change the analysis

Work on a feature branch after completing the setup in the README.

- Edit `scripts/` to change the analysis workflow.
- Edit `src/` to change reusable functions, and update their tests in `tests/`.
- Edit `analysis/permit-processing-time-prediction.qmd` to change the report and `analysis/references.bib` to update citations.
- Update the Makefile dependencies if a script starts using a new source file.

From the repository root on your computer, with Docker running, run the tests and rebuild the analysis:

```bash
docker compose run --rm analysis-env uv run --locked python -m pytest
docker compose run --rm analysis-env make all
```

The Makefile regenerates affected results, renders the report, and updates `docs/index.html`. Open that HTML file and check the text, tables, figures, and citations.

Include the changed source files, tests, and updated `docs/index.html` in your pull request. Leave generated processed data and files under `results/` out of the commit. Request a teammate's review before merging.

## Add or update dependencies

Work on a feature branch. From the repository root on your computer, add a package or change its pinned version with:

```bash
docker compose run --rm analysis-env uv add "PACKAGE==VERSION"
```

Replace `PACKAGE` and `VERSION` with the required package name and exact version. For a development dependency, such as a testing tool, use:

```bash
docker compose run --rm analysis-env uv add --dev "PACKAGE==VERSION"
```

These commands update `pyproject.toml` and `uv.lock`. Review and commit both files together, then push your branch.

The **Publish image to Docker Hub** GitHub Actions workflow builds and publishes the updated environment and commits its new image tag to `docker-compose.yml` on your branch.

After the workflow succeeds, with a clean working tree, run:

```bash
git pull --ff-only
docker compose pull
```

If you have a running Positron container, close its remote window, recreate the container, and reconnect:

```bash
docker compose up -d --force-recreate
```

Check the updated environment by running:

```bash
docker compose run --rm analysis-env uv run --locked python -m pytest
docker compose run --rm analysis-env make -B all
```

The `-B` option rebuilds all targets so the new dependencies are tested even when generated outputs already exist. Inspect the report and request teammate review before merging.

## Update the published report

GitHub Pages displays `docs/index.html`, a copy of our rendered report.

After completing the README setup, run these commands from the repository root on your feature branch, with Docker running:

```bash
docker compose pull
docker compose run --rm analysis-env make all
```

The Makefile builds the required analysis outputs, renders the report, copies it to `docs/index.html`, and ensures `docs/.nojekyll` exists.

Keep `embed-resources: true` enabled in the report's YAML header so the HTML includes its figures and styling.

Open `docs/index.html` locally and check the text, tables, figures, citations, and links. Include the updated published HTML and any source changes in your pull request for teammate review.

GitHub Pages must be configured to deploy from the `main` branch and `/docs` folder. After merging and deployment, check the [published report](https://ubc-mds-2026-27.github.io/DSCI-522-Group-38-Predicting-Vancouver-Building-Permit-Times/) again.

Before creating a release, confirm that the published report matches the version included in that release.

## Licences and sources

Respect the [project licences](LICENSE.md), and credit any third-party material you use or adapt.

This guide was prepared for Team 38 using the [DSCI 522 Milestone 1 instructions](https://ubc-mds.github.io/DSCI_522_dsci-workflows_students/assignments/milestone1.html).
