# fgqc

[![CI](https://github.com/fulcrumgenomics/fgqc/actions/workflows/python_package.yml/badge.svg?branch=main)](https://github.com/fulcrumgenomics/fgqc/actions/workflows/python_package.yml?query=branch%3Amain)
[![Python Versions](https://img.shields.io/badge/python-3.11_|_3.12-blue)](https://github.com/fulcrumgenomics/fgqc)
[![MyPy Checked](http://www.mypy-lang.org/static/mypy_badge.svg)](http://mypy-lang.org/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://docs.astral.sh/ruff/)

A MultiQC plugin and template for Fulcrum Genomics LLC

## Quick setup

Install the required Python version and `poetry` into your environment manager of choice, e.g.

```console
$ mamba create -n fgqc python=3.11 poetry
$ mamba activate fgqc
```

Note: the `virtualenvs.create false` setting in `poetry.toml` stops poetry from creating new virtual environments and forces it to use the active conda environment instead.
This can be set once per machine/user and stored in the user's poetry configuration with:

```sh
$ poetry config settings.virtualenvs.create false
```

Install `fgqc` with `poetry`.

```console
$ poetry install
```

Use `poetry` to format, lint, and test your code.
Note that `poetry run pytest` will run `mypy` and `ruff` code checks in addition to `pytest` unit tests, and will provide a unit test coverage report.

```console
$ poetry run pytest 
```

However, `pytest` will neither run the ruff formatter nor apply `ruff`'s automatic lint fixes, which can be done by calling `ruff` directly. 

```console
$ poetry run ruff format && poetry run ruff check --fix
```

Use `fgqc` at the CLI:

```console
$ fgqc hello --name Fulcrum
```
