# src/utils.py
from pathlib import Path
import json

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def get_project_root() -> Path:
    return PROJECT_ROOT

def get_config() -> dict:
    config_path = PROJECT_ROOT / "config" / "config.json"
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    with config_path.open() as f:
        return json.load(f)

def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
