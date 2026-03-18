import importlib.metadata


def test_plugin_start_configures_multiqc() -> None:
    """Test that the plugin startup function configures MultiQC as expected."""
    from multiqc import config

    from multifg.plugin import multifg_multiqc_plugin_start

    multifg_multiqc_plugin_start()

    expected_version = importlib.metadata.version("multifg")
    assert config.software_versions.get("multifg", {}).get("multifg_version") == [expected_version]
    assert config.template_dark_mode is True
    assert config.no_ai is True
