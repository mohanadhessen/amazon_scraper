# Amazon Product Scraper

A multithreaded Python scraper designed to extract product data from Amazon search results using real browser session emulation.

## Features

- Uses real browser session headers and cookies to bypass bot protection  
- Multithreaded page fetching for high performance  
- Automatic last-page detection  
- Retry mechanism with exponential backoff  
- Structured data extraction using BeautifulSoup  
- JSON output with detailed product information  
- Logging for debugging and monitoring  

## Project Structure

project/
│
├── session_loader.py      # Captures valid Amazon session data
├── amazon_scraper.py      # Main scraping script
├── amazon_parser.py       # HTML parsing logic
├── session_data.json      # Generated session file
└── products_data.json     # Final scraped output


## Data Extracted

For each product the scraper collects:

- Product name  
- Product link  
- Rating  
- Number of reviews  
- Price  
- Image URL  

## Requirements

- Python 3.8+
- curl_cffi
- beautifulsoup4
- camoufox

Install dependencies:

pip install curl_cffi beautifulsoup4 camoufox


## Usage

### Step 1 – Capture Session Data

Run the session loader to generate authenticated headers and cookies:

python session_loader.py

This creates a session_data.json file required for scraping.

### Step 2 – Run the Scraper

python amazon_scraper.py

The script will:

- Detect the total number of result pages  
- Fetch pages in parallel  
- Parse product information  
- Save everything to products_data.json  

## Output Format

The result is stored in products_data.json as a list of product groups.

## Notes

- Scraping Amazon may violate their terms of service.  
- Use responsibly and for educational purposes only.  
- Frequent requests may lead to IP blocking.

## Possible Improvements

- Add command-line arguments for search queries  
- Flatten JSON output  
- Proxy rotation support  
- Rate limit configuration  
- CSV export option  

## License

MIT License
