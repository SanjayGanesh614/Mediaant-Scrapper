import requests
import json
import os
import time

# ==============================
# CONFIG
# ==============================
BUILD_ID = "i_tGZKPjE_H3IkpFKQevP"
CATEGORY = "television"
BASE_URL = "https://www.themediaant.com"
OUTPUT_DIR = "television_json"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "x-nextjs-data": "1"
}

PARAMS = {
    "tool": CATEGORY
}

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==============================
# STEP 1: GET ALL SLUGS
# ==============================
def get_all_slugs():
    url = f"{BASE_URL}/_next/data/{BUILD_ID}/{CATEGORY}.json"
    print(f"[+] Fetching listing: {url}")

    response = requests.get(url, headers=HEADERS, params=PARAMS)
    response.raise_for_status()
    data = response.json()

    media_list = data["pageProps"]["medias"]
    slugs = [item["urlSlug"] for item in media_list]

    print(f"[+] Found {len(slugs)} items in {CATEGORY}")
    return slugs


# ==============================
# STEP 2: DOWNLOAD DETAIL JSON
# ==============================
def download_slug(slug):
    url = f"{BASE_URL}/_next/data/{BUILD_ID}/{CATEGORY}/{slug}.json"
    params = {
        "tool": CATEGORY,
        "urlSlug": slug
    }

    print(f"    → Downloading {slug}")
    response = requests.get(url, headers=HEADERS, params=params)
    response.raise_for_status()
    return response.json()


# ==============================
# STEP 3: RUN EVERYTHING
# ==============================
def run():
    slugs = get_all_slugs()

    for slug in slugs:
        try:
            data = download_slug(slug)

            filepath = os.path.join(OUTPUT_DIR, f"{slug}.json")
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

            time.sleep(0.5)  # polite delay

        except Exception as e:
            print(f"[!] Failed for {slug}: {e}")

if __name__ == "__main__":
    run()
