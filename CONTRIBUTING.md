# Development and Testing

## Setup

Install [uv](https://docs.astral.sh/uv/), then install the library and its development tools:

```bash
uv sync
```

## Primary Development Commands

To check and resolve linting issues in the codebase, run:

```bash
uv run ruff check --fix
```

To check and resolve formatting issues in the codebase, run:

```bash
uv run ruff format
```

To check the unit tests in the codebase, run:

```bash
uv run pytest
```

To check the typing in the codebase, run:

```bash
uv run mypy && uv run basedpyright
```

To generate a code coverage report after testing locally, run:

```bash
uv run coverage html
```

To check the lock file is up-to-date:

```bash
uv lock --check
```

## Previewing the Template

Render a report with the `fulcrum` template from any MultiQC-compatible data, such as the [MultiQC test data](https://github.com/MultiQC/test-data), and open it in a browser:

```bash
uv run multiqc --template fulcrum --force --outdir report/ path/to/data/
```

The template's files live in `multifg/templates/fulcrum/`, and its styles in `assets/css/fulcrum.css` build on MultiQC's Bootstrap variables.

## Shortcut Task Commands

### For Running Individual Checks

```bash
uv run poe check-lock
uv run poe check-pyproject
uv run poe check-format
uv run poe check-lint
uv run poe check-tests
uv run poe check-typing
```

### For Running All Checks

```bash
uv run poe check-all
```

### For Running Individual Fixes

```bash
uv run poe fix-format
uv run poe fix-lint
```

### For Running All Fixes

```bash
uv run poe fix-all
```

### For Running All Fixes and Checks

```bash
uv run poe fix-and-check-all
```

## Releasing

Commit titles follow [Conventional Commits](https://www.conventionalcommits.org), which group the release notes.
To release, merge a pull request titled `chore(release): bump to X.Y.Z` that sets the version in `pyproject.toml`, then tag its commit on `main` with `X.Y.Z` and push the tag.
The `publish_multifg.yml` workflow then tests, builds, and verifies the package, publishes it to PyPI, and makes a GitHub release with notes from [git-cliff](https://git-cliff.org).
