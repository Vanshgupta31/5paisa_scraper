# scraper/config.py

BASE_URL = "https://www.5paisa.com/stocks/all"
OUTPUT_EXCEL = "all_stock_script_Nov11_2025.xlsx"
CHECKPOINT_FILE = "checkpoint.json"
LOG_FILE = "scrape.log"

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0 Safari/537.36 - 5paisa-scraper/1.0"
)

SCROLL_PAUSE = 1.2  
MAX_RETRIES = 3
REQUEST_TIMEOUT = 10