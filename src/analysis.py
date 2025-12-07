# src/transform.py
import pandas as pd

from src.logger import logger
from src.utils import get_config
from src.validation import validate_sales_dataframe


def transform_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Starting data transformation")

    # Step 1: validate raw dataframe
    validate_sales_dataframe(df)

    config = get_config()
    min_valid_amount = config.get("min_valid_amount", 1)

    initial_rows = len(df)

    # Step 2: clean 'region' text (strip spaces, title case)
    if "region" in df.columns:
        df["region"] = df["region"].astype(str).str.strip().str.title()

    # Step 3: drop rows with missing 'amount'
    df = df.dropna(subset=["amount"])

    # Step 4: enforce amount >= min_valid_amount
    df = df[df["amount"] >= min_valid_amount]

    # Step 5: drop duplicate order_ids (keep first)
    if "order_id" in df.columns:
        before_dups = len(df)
        df = df.drop_duplicates(subset=["order_id"])
        after_dups = len(df)
        dropped = before_dups - after_dups
        if dropped > 0:
            logger.warning(f"Dropped {dropped} duplicate order_id rows.")

    final_rows = len(df)

    logger.info(
        f"Transformation complete. Rows before: {initial_rows}, after: {final_rows}"
    )

    return df
