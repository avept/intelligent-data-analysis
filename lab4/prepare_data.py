"""Завантажує пари речень англійська–українська для lab4.

Набір ukr-eng з https://www.manythings.org/anki/ (речення проєкту Tatoeba,
ліцензія CC-BY 2.0 France). Архів розпаковується в data/: ukr.txt — рядки
«англійське речення<TAB>український переклад<TAB>атрибуція», _about.txt — опис.
Сайт відхиляє запити без заголовків звичайного браузера, тому вони задаються явно.

Інші дані беруться з попередніх лабораторних:
  ../lab2/data/arxiv_abstracts.csv  — є в репозиторії;
  ../lab3/data/galaxy10_128.npz     — створюється скриптом ../lab3/prepare_data.py.

Запуск з каталогу lab4:  python prepare_data.py
"""

import io
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
URL = "https://www.manythings.org/anki/ukr-eng.zip"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36",
    "Accept": "application/zip,*/*",
}


def main():
    DATA.mkdir(exist_ok=True)
    if (DATA / "ukr.txt").exists():
        print("data/ukr.txt вже є")
        return
    print(f"Завантаження {URL}")
    with urllib.request.urlopen(urllib.request.Request(URL, headers=HEADERS), timeout=300) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    for name in ("ukr.txt", "_about.txt"):
        (DATA / name).write_bytes(archive.read(name))
    lines = (DATA / "ukr.txt").read_text(encoding="utf-8").count("\n")
    print(f"Готово: data/ukr.txt, {lines} пар речень")


if __name__ == "__main__":
    main()
