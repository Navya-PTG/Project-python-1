# src/extract.py
import pandas as pd

from src.logger import logger
from src.utils import get_project_root, get_config

def extract_sales_data() -> pd.DataFrame:
    logger.info("Starting data extraction from CSV")

    config = get_config()
    root = get_project_root()
    raw_path = root / config["raw_data_path"]

    if not raw_path.exists():
        logger.error(f"Raw data file not found: {raw_path}")
        raise FileNotFoundError(f"Raw data file not found: {raw_path}")

    df = pd.read_csv(raw_path)
    logger.info(f"Extraction complete. Rows extracted: {len(df)}")
    return df



