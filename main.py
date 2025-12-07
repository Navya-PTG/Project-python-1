from src.logger import logger
from src.extract import extract_sales_data
from src.transform import transform_sales_data
from src.load import load_sales_data

def main():
    logger.info("=== Sales ETL Pipeline Started ===")
    try:
        raw_df = extract_sales_data()
        clean_df = transform_sales_data(raw_df)
        load_sales_data(clean_df)
    except Exception as e:
        logger.exception(f"Pipeline failed: {e}")
        raise
    else:
        logger.info("=== Sales ETL Pipeline Finished Successfully ===")

if __name__ == "__main__":
    main()
