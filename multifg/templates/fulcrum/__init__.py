import importlib.metadata

from os.path import dirname
from typing import Literal

from multiqc.utils import config


base_fn: str = "base.html"
template_dir: str = dirname(__file__)
template_parent: Literal["default"] = "default"

version: str = importlib.metadata.version("multifg")

setattr(config, "multifg_version", version)  # noqa: B010
