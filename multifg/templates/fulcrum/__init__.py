from os.path import dirname
from typing import Literal

base_fn: str = "base.html"
template_dir: str = dirname(__file__)
template_parent: Literal["default"] = "default"

# Disables MultiQC's light/dark switching so the theme pinned in base.html always applies.
template_dark_mode: bool = False
plot_font_family: str = '"Plus Jakarta Sans", "Roboto", -apple-system, "Segoe UI", sans-serif'
