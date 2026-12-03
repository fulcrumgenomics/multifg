import importlib.metadata
from pathlib import Path

import pytest


def test_plugin_start_configures_multiqc() -> None:
    """Test that the plugin startup function configures MultiQC as expected."""
    from multiqc import config

    from multifg.plugin import multifg_multiqc_plugin_start

    multifg_multiqc_plugin_start()

    expected_version = importlib.metadata.version("multifg")
    assert config.software_versions.get("multifg", {}).get("multifg_version") == [expected_version]
    assert config.no_ai is True


@pytest.mark.parametrize("filename", ["base.html", "footer.html", "header.html", "nav.html"])
def test_template_ships_its_html(filename: str) -> None:
    """Test that the template's own HTML is packaged instead of falling back to the parent's."""
    from multifg.templates import fulcrum

    assert (Path(fulcrum.template_dir) / filename).is_file()


def test_template_forces_dark_mode() -> None:
    """Test that the template disables MultiQC theme switching and pins the dark theme."""
    from multifg.templates import fulcrum

    base = (Path(fulcrum.template_dir) / fulcrum.base_fn).read_text()

    assert fulcrum.template_dark_mode is False
    assert '<html lang="en" data-bs-theme="dark">' in base
