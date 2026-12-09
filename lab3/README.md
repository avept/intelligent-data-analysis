# Лабораторна робота 3. Нейронні мережі для табличних даних, зображень і текстів

Усі моделі побудовано і навчено в PyTorch.

1. **MLP на HTRU2** з лабораторної № 1: learning curves, приклад перенавчання, порівняння з класичними моделями лабораторної № 1.
2. **CNN на Galaxy10 DECaLS**: 17 736 знімків галактик, 10 морфологічних класів. Проста CNN з нуля проти ResNet18, попередньо навченої на ImageNet, і контрольна ResNet18 з нуля. Порівняння якості, збіжності, learning curves і впливу обсягу train (10–100%).
3. **BiLSTM на анотаціях arXiv** з лабораторної № 2: випадкові embeddings проти GloVe 6B 100d (донавчання і заморожені), по 5 seeds.

- Ноутбук з кодом, результатами і графіками: `lab3_neural_networks.ipynb`
- Звіт: `report.tex`, PDF збирається командою `tectonic report.tex` з каталогу `lab3`
- HTRU2 береться з `../lab1/data`, анотації arXiv — з `../lab2/data`

## Великі файли

Зображення Galaxy10 і вектори GloVe в репозиторій не входять: GitHub не приймає файли понад 100 МБ. Їх завантажує і готує скрипт:

```bash
python prepare_data.py
```

Він завантажує `Galaxy10_DECals.h5` (2.7 ГБ) з [Zenodo](https://zenodo.org/records/10845026), зменшує зображення до 128×128 у `data/galaxy10_128.npz` і бере `glove.6B.100d.txt` з дзеркала [stanfordnlp/glove](https://huggingface.co/stanfordnlp/glove) на HuggingFace. Ваги ResNet18 torchvision завантажує сам під час першого запуску.

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python prepare_data.py
jupyter nbconvert --to notebook --execute lab3_neural_networks.ipynb --inplace
```

Потрібна відеокарта з CUDA: на RTX 4070 Ti ноутбук виконується приблизно за 20–25 хвилин. На CPU він працюватиме, але донавчання ResNet18 триватиме години.
