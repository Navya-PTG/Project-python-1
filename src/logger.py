# src/logger.py
import logging
from pathlib import Path

# project root = parent of src
PROJECT_ROOT = Path(__file__).resolve().parents[1]

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"

# Correct StreamHandler — capital S
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()   # <— THIS LINE IS CORRECT
    ]
)

logger = logging.getLogger("sales_etl_project")
