# Лабораторна робота 4. Трансформери і моделі Hugging Face

1. **Машинний переклад EN→UK трансформером з нуля.** Encoder–decoder (multi-head attention, маски, позиційне кодування) написаний вручну на PyTorch, навчений на парах речень Tatoeba з [manythings.org/anki](https://www.manythings.org/anki/). Оцінка BLEU і chrF, порівняння з Helsinki-NLP opus-mt-en-uk, карта cross-attention.
2. **Текстові моделі Hugging Face.**
   - а) Pipeline з українською мовою: zero-shot classification (mDeBERTa-v3 XNLI), summarization (mT5 XLSum), translation (opus-mt-en-uk).
   - б) Повне донавчання SciBERT на анотаціях arXiv з лабораторної № 2, порівняння з Naive Bayes на тому самому test.
3. **Зображення.**
   - а) Image-to-Image зі SDXL Turbo: знімок галактики з Galaxy10 перетворюється за трьома текстовими описами.
   - б) Ознаки DINOv2 для 10 зображень Galaxy10, L2-нормування, попарні евклідові відстані, найближча і найвіддаленіша пари.

- Ноутбук з кодом, результатами і графіками: `lab4_transformers.ipynb`
- Звіт: `report.tex`, PDF збирається командою `tectonic report.tex` з каталогу `lab4`

## Дані

- Пари речень (25 МБ) в репозиторій не входять, їх завантажує `python prepare_data.py` у `data/ukr.txt`. Ліцензія речень — CC-BY 2.0 France, проєкт [Tatoeba](https://tatoeba.org).
- Анотації arXiv беруться з `../lab2/data/arxiv_abstracts.csv`.
- Зображення Galaxy10 — з `../lab3/data/galaxy10_128.npz`, їх готує `../lab3/prepare_data.py`.
- Моделі Hugging Face (близько 12 ГБ) завантажуються автоматично при першому запуску.

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter nbconvert --to notebook --execute lab4_transformers.ipynb --inplace --ExecutePreprocessor.timeout=-1
```

`transformers` зафіксовано на версії 4.57: у версії 5 pipeline `summarization` і `translation` прибрано. Потрібна відеокарта з CUDA, на RTX 4070 Ti ноутбук виконується приблизно за 7 хвилин.
