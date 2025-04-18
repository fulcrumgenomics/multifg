import importlib.metadata
import logging


def multifg_multiqc_plugin_start() -> None:
    """Set all the configuration needed for this MultiQC plugin."""
    from multiqc.utils import config

    version: str = importlib.metadata.version("multifg")

    config.software_versions["multifg_version"] = version  # pyright: ignore[reportUnknownMemberType]

    log = logging.getLogger("multiqc")

    log.info(f"Starting Fulcrum Genomics LLC MultiQC plugin `multifg` version {version}")
