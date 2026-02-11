from bs4 import BeautifulSoup
import logging

def amazon_parser(page):
    products_data = []
    soup = BeautifulSoup(page, "html.parser")
    products = soup.select("div[data-component-type='s-search-result']")

    for idx, product in enumerate(products, start=1):
        try:
            title_link = product.select_one("a.a-link-normal.s-line-clamp-2.s-link-style.a-text-normal")
            if title_link:
                link = "https://www.amazon.com" + title_link["href"].split("?")[0]
                h2_tag = title_link.find("h2")
                if h2_tag and h2_tag.has_attr("aria-label"):
                    name = h2_tag["aria-label"].strip()
                else:
                    name_tag = title_link.find("span")
                    name = name_tag.get_text(strip=True) if name_tag else None
            else:
                link = None
                name = None

            # Rating
            rating_tag = product.select_one("span.a-icon-alt")
            rating = rating_tag.get_text(strip=True) if rating_tag else None

            # Reviews
            reviews_tag = product.select_one("div[data-csa-c-slot-id='alf-reviews'] span.a-size-base")
            reviews = reviews_tag.get_text(strip=True) if reviews_tag else None

            # Price with fallback
            price_tag = product.select_one("span.a-price > span.a-offscreen")
            if price_tag:
                price = price_tag.get_text(strip=True)
            else:
                alt_price_tag = product.select_one("div.a-row.a-size-base.a-color-secondary span.a-color-base")
                price = alt_price_tag.get_text(strip=True) if alt_price_tag else None

            # Image
            img_tag = product.select_one("img.s-image")
            image_url = img_tag["src"] if img_tag else None

            products_data.append({
                "name": name,
                "link": link,
                "rating": rating,
                "reviews": reviews,
                "price": price,
                "image": image_url
            })

            logging.debug(f"Parsed product {idx}: {name}")

        except Exception as e:
            logging.error(f"Error parsing product {idx}: {e}")

    logging.info(f"Finished parsing. Total products parsed: {len(products_data)}")
    return products_data
