import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os

# TASK 2: Fetch page HTML
def fetch_page(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print("Error fetching:", url)
        return None

# TASK 3: Extract links
def extract_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    links = []

    for tag in soup.find_all("a", href=True):
        full_url = urljoin(base_url, tag["href"])
        links.append(full_url)

    return links

# TASK 5: Saves HTML
def save_page(content, count):
    os.makedirs("pages", exist_ok=True)
    filename = f"pages/page_{count}.html"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return filename

# TASK 4: Crawler loop
def crawler(seed_url):
    queue = [seed_url]
    visited = set()
    page_count = 1

    while queue and page_count <= 5:

        url = queue.pop(0)

        if url in visited:
            continue

        print("Fetching:", url)

        html = fetch_page(url)
        if html is None:
            continue

        visited.add(url)

        file = save_page(html, page_count)

        links = extract_links(html, url)

        print("Saved:", file)
        print("Extracted", len(links), "links")

        for link in links:
            if link not in visited:
                queue.append(link)

        page_count += 1

    print("\nCrawling Finished!")

# Starting crawler
crawler("https://www.unishivaji.ac.in/")
