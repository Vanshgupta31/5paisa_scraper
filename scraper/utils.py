# scraper/utils.py

import json, os, time, logging, re
from pathlib import Path
import httpx

from .config import CHECKPOINT_FILE, MAX_RETRIES, REQUEST_TIMEOUT

logger = logging.getLogger(__name__)

def normalize_name(name: str) -> str:
    if not name:
        return ""
    n = name.strip().lower()
    n = re.sub(r'[^a-z0-9\s]', '', n)
    n = re.sub(r'\s+', ' ', n)
    return n

def load_checkpoint():
    if Path(CHECKPOINT_FILE).exists():
        with open(CHECKPOINT_FILE, 'r') as f:
            return json.load(f)
    return {"items": [], "pos": 0}

def save_checkpoint(data):
    with open(CHECKPOINT_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def validate_logo_url(url: str) -> str:
    if not url:
        return "Broken or Missing"
    
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = httpx.head(url, follow_redirects=True, timeout=REQUEST_TIMEOUT)
            ct = r.headers.get("content-type", "")
            if r.status_code == 200 and ct.startswith("image"):
                return "Valid"
            
            r2 = httpx.get(url, follow_redirects=True, timeout=REQUEST_TIMEOUT)
            ct2 = r2.headers.get("content-type", "")
            if r2.status_code == 200 and ct2.startswith("image"):
                return "Valid"

            return "Broken or Missing"

        except Exception as e:
            logger.warning(f"Attempt {attempt}: error validating logo {url}: {e}")
            time.sleep(attempt * 0.5)

    return "Broken or Missing"