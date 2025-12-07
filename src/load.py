# src/load.py
from datetime import datetime
import pandas as pd

from src.logger import logger
from src.utils import get_project_root, get_config, ensure_dir

def load_sales_data(clean_df: pd.DataFrame) -> None:
    logger.info("Starting data load to CSV")

    config = get_config()
    root = get_project_root()

    processed_path = root / config["processed_data_path"]
    report_path = root / config["report_path"]

    # Make sure folders exist
    ensure_dir(processed_path.parent)
    ensure_dir(report_path.parent)

    # Save cleaned data
    clean_df.to_csv(processed_path, index=False)
    logger.info(f"Cleaned data saved to {processed_path}")

    # Append simple text report
    with report_path.open("a", encoding="utf-8") as f:
        f.write(
            f"{datetime.now().isoformat()} - "
            f"Loaded {len(clean_df)} clean rows into {processed_path.name}\n"
        )

    logger.info(f"Report updated at {report_path}")
    logger.info("Data load complete")
