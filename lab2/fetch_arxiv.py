"""Завантажує анотації статей arXiv за 2025 рік для трьох архівів фізики.

Для кожного архіву і кожного місяця 2025 року робиться один запит до
публічного API arXiv (https://info.arxiv.org/help/api/). Стаття потрапляє
у вибірку лише тоді, коли архів є її основною категорією (primary category):
крос-листинги з інших архівів відкидаються, тож одна стаття має одну мітку.
Потім із кожного класу випадково, з фіксованим seed, береться однакова
кількість статей. Результат зберігається в data/arxiv_abstracts.csv.

Запуск з каталогу lab2:  python fetch_arxiv.py
"""

import csv
import random
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = "{http://arxiv.org/schemas/atom}"

# мітка класу -> запит за категорією, префікс основної категорії
CLASSES = {
    "astro-ph": ("cat:astro-ph.*", "astro-ph"),
    "hep-ph": ("cat:hep-ph", "hep-ph"),
    "cond-mat": ("cat:cond-mat.*", "cond-mat"),
}
YEAR = 2025
PER_MONTH = 250          # результатів на один запит
PER_CLASS = 1200         # скільки статей лишити в кожному класі
SEED = 42
PAUSE = 3.5              # arXiv просить не частіше одного запиту на 3 с
OUT = Path(__file__).resolve().parent / "data" / "arxiv_abstracts.csv"


def month_window(month):
    last_day = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]
    return f"[{YEAR}{month:02d}010000 TO {YEAR}{month:02d}{last_day}2359]"


def fetch(query):
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
            "max_results": PER_MONTH,
            "sortBy": "submittedDate",
            "sortOrder": "ascending",
        }
    )
    request = urllib.request.Request(
        f"{API}?{params}", headers={"User-Agent": "iad-lab2-student-script/1.0"}
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return ET.fromstring(response.read())
        except Exception as error:  # мережа або тимчасова відмова API
            print(f"  повтор {attempt + 1}: {error}", file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"API не відповів на запит {query!r}")


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def main():
    rows = {}
    for label, (category_query, prefix) in CLASSES.items():
        kept = 0
        for month in range(1, 13):
            query = f"{category_query} AND submittedDate:{month_window(month)}"
            feed = fetch(query)
            for entry in feed.iter(f"{ATOM}entry"):
                primary = entry.find(f"{ARXIV}primary_category").get("term")
                if not primary.startswith(prefix):
                    continue
                arxiv_id = entry.find(f"{ATOM}id").text.rsplit("/abs/", 1)[-1]
                arxiv_id = re.sub(r"v\d+$", "", arxiv_id)
                if arxiv_id in rows:
                    continue
                rows[arxiv_id] = {
                    "arxiv_id": arxiv_id,
                    "published": entry.find(f"{ATOM}published").text[:10],
                    "primary_category": primary,
                    "label": label,
                    "title": clean(entry.find(f"{ATOM}title").text),
                    "abstract": clean(entry.find(f"{ATOM}summary").text),
                }
                kept += 1
            print(f"{label} {YEAR}-{month:02d}: всього з основною категорією {kept}")
            time.sleep(PAUSE)

    rng = random.Random(SEED)
    sample = []
    for label in CLASSES:
        pool = sorted(
            (row for row in rows.values() if row["label"] == label),
            key=lambda row: row["arxiv_id"],
        )
        if len(pool) < PER_CLASS:
            raise RuntimeError(f"{label}: лише {len(pool)} статей, потрібно {PER_CLASS}")
        sample.extend(rng.sample(pool, PER_CLASS))
    sample.sort(key=lambda row: (row["label"], row["arxiv_id"]))

    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(sample[0]))
        writer.writeheader()
        writer.writerows(sample)
    print(f"Збережено {len(sample)} рядків у {OUT}")


if __name__ == "__main__":
    main()
