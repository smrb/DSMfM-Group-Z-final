"""Settings used when the report is rendered.

This file is loaded by the setup chunk of `report/report.qmd`. It sets up
logging and makes sure that the folder `data/processed/` exists.
(Structure taken from the data science template of Ilia Azizi.)
"""

from __future__ import annotations

import logging
import os
from pathlib import Path


def configure_environment(project_root: Path | None = None) -> None:
    """Set up logging and the data folders before the report is rendered."""

    if project_root is None:
        project_root = Path.cwd()

    _configure_logging()
    _ensure_data_directories(project_root)

    # No global seed here: the models of the report set random_state=42 themselves.


def _configure_logging() -> None:
    """Ensure a basic logging configuration is available."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )


def _ensure_data_directories(project_root: Path) -> None:
    """Create processed data directory if it does not exist."""

    processed_dir = project_root / "data" / "processed"
    try:
        processed_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        logging.getLogger(__name__).warning(
            "Unable to create processed data directory %s: %s",
            processed_dir,
            exc,
        )

    # Load environment variables from a `.env` file if there is one.
    dotenv_path = project_root / ".env"
    if dotenv_path.is_file():
        _load_dotenv(dotenv_path)


def _load_dotenv(dotenv_path: Path) -> None:
    """Load key-value pairs from a `.env` file into the environment."""

    with dotenv_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, _, value = line.partition("=")
            if key:
                os.environ.setdefault(key.strip(), value.strip())


