# scraper/run_scraper.py
import time, logging, os
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
import pandas as pd
from urllib.parse import urljoin
from tqdm import tqdm

from .config import BASE_URL, OUTPUT_EXCEL, LOG_FILE, USER_AGENT, SCROLL_PAUSE
from .utils import normalize_name, validate_logo_url

logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)
logger.addHandler(logging.StreamHandler())

DEBUG_HTML = "debug_page.html"
DEBUG_PNG = "debug_page.png"

def save_debug_files(page):
    # Save screenshot + HTML so you can inspect what the browser saw
    try:
        page.screenshot(path=DEBUG_PNG, full_page=True)
    except Exception as e:
        print("Warning: could not save screenshot:", e)
    try:
        html = page.content()
        with open(DEBUG_HTML, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Saved debug files: {DEBUG_HTML}, {DEBUG_PNG}")
    except Exception as e:
        print("Warning: could not save HTML:", e)

def find_working_selector(soup):
    """
    Try several selectors and return the (selector, list_of_nodes) tuple for the first that finds nodes.
    """
    candidates = [
        ("table tbody tr", lambda s: s.select("table tbody tr")),
        ("table tr", lambda s: s.select("table tr")),
        ("div[data-testid='stockCard']", lambda s: s.select("div[data-testid='stockCard']")),
        ("div[class*='stockCard']", lambda s: s.select("div[class*='stockCard']")),
        ("div[class*='card']", lambda s: s.select("div[class*='card']")),
        ("li", lambda s: s.select("li")),
        ("div[role='row']", lambda s: s.select("div[role='row']")),
        ("tr[data-row]", lambda s: s.select("tr[data-row']")),
    ]
    for sel, fn in candidates:
        try:
            nodes = fn(soup)
            if nodes and len(nodes) > 0:
                return sel, nodes
        except Exception:
            continue
    return None, []

def extract_from_row(node):
    """
    Given a BeautifulSoup node (tr or div), attempt to extract company name and logo url with fallbacks.
    """
    # Try to find an img in node
    img = node.find("img")
    logo = ""
    if img:
        logo = img.get("src") or img.get("data-src") or img.get("data-original") or ""
    # Try multiple ways to get company name
    name = ""
    # first prefer alt text of image
    if img and img.has_attr("alt") and img["alt"].strip():
        name = img["alt"].strip()
    if not name:
        # anchor text
        a = node.find("a")
        if a and a.get_text(strip=True):
            name = a.get_text(strip=True)
    if not name:
        # try strong/h3/h2/p/span inside node
        for tag in ("h3","h2","h1","strong","p","span","div"):
            t = node.find(tag)
            if t and t.get_text(strip=True):
                name = t.get_text(strip=True)
                break
    if not name:
        # fallback to all text of node
        name = node.get_text(separator=" ", strip=True)[:200]
    # normalize logo absolute
    if logo and logo.startswith("//"):
        logo = "https:" + logo
    elif logo and logo.startswith("/"):
        logo = urljoin(BASE_URL, logo)
    return name, logo

def scroll_page_until_stable(page, max_attempts=80):
    """
    Scroll until no more page height changes (or until max_attempts).
    """
    prev_height = -1
    stable = 0
    attempts = 0
    while attempts < max_attempts and stable < 4:
        attempts += 1
        page.evaluate("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(SCROLL_PAUSE)
        new_height = page.evaluate("document.body.scrollHeight")
        if new_height == prev_height:
            stable += 1
        else:
            stable = 0
        prev_height = new_height
    return attempts, stable

def run():
    print("Starting robust Playwright scraper (debug mode)...")
    all_items = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # show browser so you can watch
        page = browser.new_page(user_agent=USER_AGENT)

        try:
            print("Opening page:", BASE_URL)
            page.goto(BASE_URL, timeout=60000)
            # wait for network idle or a short sleep if network idle not reliable
            try:
                page.wait_for_load_state("networkidle", timeout=15000)
            except PWTimeout:
                pass
            time.sleep(2)

            # scroll thoroughly to let JS render potential table / lazy items
            print("Scrolling page to load dynamic content...")
            scroll_page_until_stable(page, max_attempts=60)
            time.sleep(2)

            html = page.content()
            soup = BeautifulSoup(html, "html.parser")

            sel, nodes = find_working_selector(soup)
            if not nodes:
                print("No candidate nodes found with our selectors. Saving debug files for inspection.")
                save_debug_files(page)
                print("Please open debug_page.html (in your project folder) and send me a screenshot of a single row's HTML or paste it here.")
                browser.close()
                return

            print(f"Working selector chosen: {sel} (found {len(nodes)} nodes)")

            # Extract data from nodes
            for node in nodes:
                name, logo = extract_from_row(node)
                if name:
                    all_items.append({"company_name": name, "logo_url": logo})

            print("Raw extracted items:", len(all_items))

            # dedupe and normalize
            final = []
            seen = set()
            for rec in all_items:
                key = normalize_name(rec["company_name"])
                if key and key not in seen:
                    seen.add(key)
                    final.append(rec)

            print("Unique items after dedupe:", len(final))

            # validate logos (quick)
            rows = []
            for i, rec in enumerate(tqdm(final, desc="Validating logos"), start=1):
                status = validate_logo_url(rec["logo_url"])
                rows.append({
                    "serial_no": i,
                    "company_name": rec["company_name"],
                    "logo_url": rec["logo_url"],
                    "notes": status
                })

            df = pd.DataFrame(rows)
            df.to_excel(OUTPUT_EXCEL, index=False)
            print(f"Saved Excel: {OUTPUT_EXCEL}")

        except Exception as e:
            print("ERROR during run:", e)
            try:
                save_debug_files(page)
            except Exception:
                pass
        finally:
            try:
                browser.close()
            except Exception:
                pass

if __name__ == "__main__":
    run()
    