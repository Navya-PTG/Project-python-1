# src/validation.py
import pandas as pd

from src.logger import logger

# Columns that MUST exist in the sales CSV
REQUIRED_COLUMNS = {"order_id", "amount", "region"}


def validate_sales_dataframe(df: pd.DataFrame) -> None:
    """
    Validate that the sales dataframe has required structure and types.
    Raises exceptions if data is not usable.
    """
    # 1) Check required columns
    missing_cols = REQUIRED_COLUMNS - set(df.columns)
    if missing_cols:
        msg = f"Missing required columns: {missing_cols}"
        logger.error(msg)
        raise ValueError(msg)

    # 2) Check not empty
    if df.empty:
        msg = "Sales dataframe is empty after extraction."
        logger.error(msg)
        raise ValueError(msg)

    # 3) Check 'amount' is numeric
    if not pd.api.types.is_numeric_dtype(df["amount"]):
        msg = "Column 'amount' must be numeric."
        logger.error(msg)
        raise TypeError(msg)

    # 4) Log duplicates info (warning only)
    dup_count = df.duplicated(subset=["order_id"]).sum()
    if dup_count > 0:
        logger.warning(f"Found {dup_count} duplicate order_id rows.")
    else:
        logger.info("No duplicate order_id rows found.")
