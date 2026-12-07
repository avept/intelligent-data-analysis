# Лабораторна робота 2. Зниження розмірності, кластеризація і класифікація текстів

Три частини, два набори даних.

1. **PCA і t-SNE** на наборі [HTRU2](https://archive.ics.uci.edu/dataset/372/htru2) з лабораторної № 1: класифікація SVM до і після PCA, візуалізація у 2D.
2. **K-Means** на тому самому HTRU2 без міток класу: вибір `k` за elbow method і silhouette score, порівняння кластерів зі справжніми класами.
3. **Класифікація текстів**: анотації статей arXiv за 2025 рік із трьох архівів — `astro-ph` (астрофізика), `hep-ph` (фізика частинок), `cond-mat` (конденсований стан), по 1 200 статей. Очищення, WordCloud, TF-IDF, Naive Bayes, logistic regression і linear SVM.

- Ноутбук з кодом, результатами і графіками: `lab2_unsupervised_text.ipynb`
- Звіт: `report.tex`, PDF збирається командою `tectonic report.tex` з каталогу `lab2`
- HTRU2 і параметри SVM беруться з `../lab1/data` та `../lab1/results/summary.json`
- Анотації arXiv: `data/arxiv_abstracts.csv`, зібрані скриптом `fetch_arxiv.py` через [API arXiv](https://info.arxiv.org/help/api/). Мітка класу — основна категорія статті.

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute lab2_unsupervised_text.ipynb --inplace
```

Повторно завантажувати анотації не потрібно. Щоб зібрати набір заново, запустіть `python fetch_arxiv.py`: це близько 40 запитів до API з паузою 3.5 с. Склад вибірки може трохи відрізнятися, якщо arXiv змінить метадані статей.
