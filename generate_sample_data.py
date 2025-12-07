import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent
RAW_PATH = PROJECT_ROOT / "data" / "raw" / "sales_data.csv"

REGIONS = ["North", "South", "East", "West", "Central", "Unknown"]

def random_date(start_days_ago=90):
    """Generate a random date within the last `start_days_ago` days."""
    today = datetime.today()
    delta_days = random.randint(0, start_days_ago)
    return (today - timedelta(days=delta_days)).date().isoformat()

def generate_sales_data(n_rows: int = 100):
    rows = []
    for i in range(1, n_rows + 1):
        amount = random.randint(-50, 500)  # includes bad values
        region = random.choice(REGIONS)
        
        # introduce some dirty data on purpose
        if random.random() < 0.05:
            region = "  " + region.lower() + "  "  # messy spacing + case
        
        if random.random() < 0.05:
            amount = None  # missing amount
        
        row = {
            "order_id": i,
            "amount": amount,
            "region": region,
            "order_date": random_date()
        }
        rows.append(row)
    
    df = pd.DataFrame(rows)
    return df

def main():
    df = generate_sales_data(200)  # generate 200 rows
    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_PATH, index=False)
    print(f"Generated {len(df)} rows at {RAW_PATH}")

if __name__ == "__main__":
    main()
