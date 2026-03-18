import importlib.metadata
import logging


def multifg_multiqc_plugin_start() -> None:
    """Set all the configuration needed for this MultiQC plugin."""
    from multiqc import config

    version: str = importlib.metadata.version("multifg")

    config.software_versions.setdefault("multifg", {})["multifg_version"] = [version]
    config.update({"template_dark_mode": True, "no_ai": True})

    log = logging.getLogger("multiqc")

    log.info(f"Starting Fulcrum Genomics MultiQC plugin `multifg` version {version}")
