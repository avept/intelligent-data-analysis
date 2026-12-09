"""Готує великі файли даних для lab3, яких немає в репозиторії.

1. Galaxy10 DECaLS (Leung & Bovy, astroNN): 17 736 кольорових зображень галактик
   256×256, 10 морфологічних класів. Файл h5 (2.7 ГБ) завантажується з Zenodo
   в data/raw/, а потім кожне зображення зменшується до 128×128 (фільтр Lanczos)
   і зберігається в data/galaxy10_128.npz (uint8, близько 0.9 ГБ).
2. GloVe 6B (Pennington et al., 2014), 100-вимірні вектори для 400 тис. слів.
   Архів береться з дзеркала stanfordnlp на HuggingFace, бо сайт Stanford
   доступний не завжди. З архіву лишається тільки data/raw/glove.6B.100d.txt.

Запуск з каталогу lab3:  python prepare_data.py
"""

import shutil
import urllib.request
import zipfile
from pathlib import Path

import h5py
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
GALAXY_URL = "https://zenodo.org/records/10845026/files/Galaxy10_DECals.h5"
GALAXY_H5 = RAW / "Galaxy10_DECals.h5"
GALAXY_NPZ = ROOT / "data" / "galaxy10_128.npz"
GLOVE_URL = "https://huggingface.co/stanfordnlp/glove/resolve/main/glove.6B.zip"
GLOVE_TXT = RAW / "glove.6B.100d.txt"
SIZE = 128


def download(url, target):
    print(f"Завантаження {url}")
    request = urllib.request.Request(url, headers={"User-Agent": "iad-lab3-student-script/1.0"})
    with urllib.request.urlopen(request, timeout=600) as response, target.open("wb") as handle:
        shutil.copyfileobj(response, handle, length=1 << 22)


def prepare_galaxy10():
    if GALAXY_NPZ.exists():
        print("Вже є", GALAXY_NPZ)
        return
    if not GALAXY_H5.exists():
        download(GALAXY_URL, GALAXY_H5)
    with h5py.File(GALAXY_H5, "r") as handle:
        print("Ключі h5:", list(handle.keys()))
        labels = handle["ans"][:].astype(np.int64)
        images = handle["images"]
        small = np.empty((len(labels), SIZE, SIZE, 3), dtype=np.uint8)
        for start in range(0, len(labels), 1000):
            chunk = images[start : start + 1000]
            for offset, image in enumerate(chunk):
                small[start + offset] = np.asarray(
                    Image.fromarray(image).resize((SIZE, SIZE), Image.Resampling.LANCZOS)
                )
            print(f"  {min(start + 1000, len(labels))}/{len(labels)}")
    np.savez(GALAXY_NPZ, images=small, labels=labels)
    print("Збережено", GALAXY_NPZ, small.shape)


def prepare_glove():
    if GLOVE_TXT.exists():
        print("Вже є", GLOVE_TXT)
        return
    archive = RAW / "glove.6B.zip"
    download(GLOVE_URL, archive)
    with zipfile.ZipFile(archive) as handle:
        handle.extract(GLOVE_TXT.name, RAW)
    archive.unlink()
    print("Збережено", GLOVE_TXT)


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    prepare_galaxy10()
    prepare_glove()
