# multifg

[![PyPi Release](https://badge.fury.io/py/multifg.svg)](https://badge.fury.io/py/multifg)
[![CI](https://github.com/fulcrumgenomics/multifg/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/fulcrumgenomics/multifg/actions/workflows/tests.yml?query=branch%3Amain)
[![Python Versions](https://img.shields.io/badge/python-3.11_|_3.12_|_3.13_|_3.14-blue)](https://github.com/fulcrumgenomics/multifg)
[![MultiQC](https://img.shields.io/badge/MultiQC-%E2%89%A51.35-orange)](https://docs.seqera.io/multiqc)
[![basedpyright](https://img.shields.io/badge/basedpyright-checked-42b983)](https://docs.basedpyright.com/latest/)
[![mypy](https://www.mypy-lang.org/static/mypy_badge.svg)](https://mypy-lang.org/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://docs.astral.sh/uv/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://docs.astral.sh/ruff/)

A MultiQC plugin and report template for Fulcrum Genomics.

## Installation

The package can be installed with `pip`:

```bash
pip install multifg
```

## Using the MultiQC Template

```bash
multiqc --template fulcrum ./path-to-data
```

The `fulcrum` template renders a dark report in the Fulcrum Genomics palette:

- The report is self-contained: its font and logo are embedded, so it opens offline and makes no network requests.
- The dark theme always applies, whatever light or dark setting the reader's system uses.
- The usual MultiQC header options are supported, such as `title`, `subtitle`, `intro_text`, `report_comment`, `report_header_info`, and `custom_logo`.

For example, with this `multiqc_config.yaml`:

```yaml
title: "Hybrid Capture QC"
subtitle: "Run 42"
report_comment: "Two samples failed bait design checks and should be re-captured."
report_header_info:
  - Contact: "QC Team"
  - Sequencing Platform: "NovaSeq X"
```

## The MultiQC Plugin

While `multifg` is installed, every MultiQC run, with any template, lists `multifg` under Software Versions and turns off MultiQC's AI features.

## Development and Testing

See the [contributing guide](./CONTRIBUTING.md) for more information.
