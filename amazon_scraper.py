from curl_cffi import requests
from bs4 import BeautifulSoup
import json
import time
import random
from threading import Thread
from amazon_parser import amazon_parser
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# Load session data
with open("session_data.json", "r", encoding="utf-8") as f:
    session_data = json.load(f)

headers = session_data.get("headers", {})
cookies = {cookie["name"]: cookie["value"] for cookie in session_data.get("cookies", [])}

products_data = []

# Get last page
current_page = 1
url = f"https://www.amazon.com/s?k=rtx&page={current_page}" #Fetching initial page to determine last page:

response = requests.get(url, cookies=cookies, headers=headers, timeout=15)
soup = BeautifulSoup(response.text, "html.parser")
try:
    last_page_tag = soup.select('span.s-pagination-item.s-pagination-disabled')
    last_page = int(last_page_tag[-1].get_text(strip=True))
except Exception as e:
    logging.warning(f"Could not detect last page, defaulting to 1. Error: {e}")
    last_page = 1


# Function to fetch one page with retries
def fetch_page(page_number, max_retries=5):
    url = f"https://www.amazon.com/s?k=rtx&page={page_number}"
    logging.info(f"Fetching page {page_number}")

    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url, cookies=cookies, headers=headers, timeout=15)
            
            # check for HTTP errors
            response.raise_for_status()

            data = amazon_parser(response.text)
            products_data.append(data)
            break  # success, exit loop

        except Exception as e:
            logging.warning(f"Attempt {attempt} failed for page {page_number}: {e}")

            if attempt == max_retries:
                logging.error(f"Giving up on page {page_number} after {max_retries} attempts")
            else:
                # Exponential backoff
                sleep_time = random.uniform(2, 5) * attempt
                logging.info(f"Retrying page {page_number} in {sleep_time:.1f} seconds...")
                time.sleep(sleep_time)

    # Small base delay to avoid blocks
    time.sleep(random.uniform(2, 5))



batch_size = 5
page = 1

while page <= last_page:
    threads = []
    for i in range(batch_size):
        if page > last_page:
            break
        t = Thread(target=fetch_page, args=(page,))
        t.start()
        threads.append(t)
        page += 1

    # Wait for all threads in the batch to finish
    for t in threads:
        t.join()



with open('products_data.json', 'w', encoding='utf-8') as f:

    json.dump(products_data, f, indent=4, ensure_ascii=False)
logging.info("Script finished successfully.")


with open("products_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

total = sum(len(group) for group in data)
logging.info(f"total products = {total}")
