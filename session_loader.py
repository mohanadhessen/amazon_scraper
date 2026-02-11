import json
from camoufox.sync_api import Camoufox

with Camoufox() as browser:
    context = browser.new_context(permissions=["geolocation"])
    page = context.new_page()

    captured_headers = {}

    def on_request(request):
        if request.url.startswith("https://www.amazon.com/s?k=rtx&page=1"):
            captured_headers.update(request.headers)

    page.on("request", on_request)

    page.goto("https://www.amazon.com/s?k=rtx&page=1", wait_until="networkidle")

    cookies = context.cookies()

    with open("session_data.json", "w", encoding="utf-8") as f:
        json.dump({"headers": captured_headers, "cookies": cookies}, f, ensure_ascii=False, indent=2)
