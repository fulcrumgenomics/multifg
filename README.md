# multifg

[![PyPi Release](https://badge.fury.io/py/multifg.svg)](https://badge.fury.io/py/multifg)
[![CI](https://github.com/fulcrumgenomics/multifg/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/fulcrumgenomics/multifg/actions/workflows/tests.yml?query=branch%3Amain)
[![MultiQC](https://img.shields.io/badge/MultiQC-%E2%89%A51.35-orange)](https://docs.seqera.io/multiqc)
[![basedpyright](https://img.shields.io/badge/basedpyright-checked-42b983)](https://docs.basedpyright.com/latest/)
[![mypy](https://www.mypy-lang.org/static/mypy_badge.svg)](https://mypy-lang.org/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://docs.astral.sh/ruff/)

A MultiQC plugin and report template for Fulcrum Genomics.

![Top of an RNA-seq report in the fulcrum template, with a sidebar, header, General Statistics table, and STAR alignment plot](https://raw.githubusercontent.com/fulcrumgenomics/multifg/main/.github/img/fulcrum_report.png)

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

- Self-contained: the font and logo are embedded, so reports open offline.
- Always dark, whatever the reader's system theme.
- Supports MultiQC's header options, such as `title`, `subtitle`, and `report_comment`.

For example, with this `multiqc_config.yaml`:

```yaml
title: "Hybrid Capture QC"
subtitle: "Run 42"
report_comment: "Two samples failed bait design checks and should be re-captured."
report_header_info:
  - Contact: "QC Team"
  - Sequencing Platform: "NovaSeq X"
```

## Development and Testing

See the [contributing guide](./CONTRIBUTING.md) for more information.
