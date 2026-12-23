import csv
import sys
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://news.ycombinator.com/news?p={page}"
HEADERS = {"User-Agent": "Mozilla/5.0 (weather-cli-lab)"}


def fetch_page(page):
    r = requests.get(BASE.format(page=page), headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.text


def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for row in soup.select("tr.athing"):
        a = row.select_one("span.titleline > a")
        if not a:
            continue
        title = a.get_text(strip=True)
        url = a.get("href", "")
        sub = row.find_next_sibling("tr")
        score, author = "", ""
        if sub:
            s = sub.select_one("span.score")
            if s:
                score = s.get_text(strip=True).replace("points", "").strip()
            u = sub.select_one("a.hnuser")
            if u:
                author = u.get_text(strip=True)
        items.append({"title": title, "url": url, "score": score, "author": author})
    return items


def scrape(pages):
    out = []
    for p in range(1, pages + 1):
        try:
            html = fetch_page(p)
        except Exception as e:
            print(f"page {p}: error {e}")
            continue
        items = parse(html)
        print(f"page {p}: {len(items)} items")
        out.extend(items)
        time.sleep(1)
    return out


def save_csv(items, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["title", "url", "score", "author"])
        w.writeheader()
        w.writerows(items)


def main():
    pages = 3
    if len(sys.argv) > 1:
        try:
            pages = int(sys.argv[1])
        except ValueError:
            pass
    items = scrape(pages)
    save_csv(items, "news.csv")
    print(f"saved {len(items)} -> news.csv")


if __name__ == "__main__":
    main()