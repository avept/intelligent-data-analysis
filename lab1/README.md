# Лабораторна робота 1. Класифікація кандидатів у пульсари

Бінарна класифікація набору [HTRU2](https://archive.ics.uci.edu/dataset/372/htru2) (UCI 372, DOI [10.24432/C5DK6R](https://doi.org/10.24432/C5DK6R)). Кожен кандидат описаний вісьмома вибірковими моментами двох емпіричних розподілів: профілю імпульсу і кривої DM–SNR. Клас `1` — пульсар, клас `0` — шум або радіозавада.

Локальна копія файлу без заголовка лежить у `data/HTRU_2.csv`. Порядок колонок узято з `data/Readme.txt`: середнє, стандартне відхилення, ексцес, асиметрія профілю, потім ті самі чотири статистики кривої DM–SNR, далі клас.

- Ноутбук з кодом, результатами і графіками: `lab1_classification.ipynb`
- Звіт: `report.tex`, PDF збирається командою `tectonic report.tex` з каталогу `lab1`

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute lab1_classification.ipynb --inplace
```

Ноутбук очікує каталог `data` поруч із собою.
