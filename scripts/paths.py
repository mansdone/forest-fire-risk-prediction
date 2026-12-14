"""Shared data locations for the pipeline.

Raw NASA downloads go in data/raw/ (one folder per variable, see README).
Override the raw location with the FIRE_RAW_DIR environment variable.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = Path(os.environ.get("FIRE_RAW_DIR", ROOT / "data" / "raw"))
INTERIM_DIR = ROOT / "data" / "interim"
PROCESSED_DIR = ROOT / "data" / "processed"

INTERIM_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
