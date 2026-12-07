# Лабораторна робота 14. Веб-додаток + машинне навчання

Самостійна робота, **варіант 4 — Clickbait Detection**.

- Датасет: `clickbait_data.csv` (створюється автоматично при першому запуску `train_model.py`; 32 000 заголовків, 50/50). Це той самий набір, що й на Kaggle
  (amananandrai/clickbait-dataset); першоджерело — Chakraborty et al., *Stop Clickbait*,
  ASONAM 2016 (репозиторій bhargaviparanjape/clickbait, ліцензія MIT).
- `train_model.py` — очищення тексту, TF-IDF (1–2-грами), логістична регресія, збереження
  `model.pkl` і `vectorizer.pkl`. Стоп-слова не видаляються, бо «you», «this», «will» —
  характерні ознаки клікбейту.
- `app.py` + `templates/index.html` — Flask-інтерфейс: введення заголовка → CLICKBAIT / NOT CLICKBAIT
  і впевненість моделі.

## Результат навчання
```
Accuracy: 0.9759
               precision    recall  f1-score
not clickbait       0.97      0.98      0.98
    clickbait       0.98      0.97      0.98
```

## Запуск
```bash
pip install -r requirements.txt
python train_model.py      # один раз: завантажує датасет (якщо його немає) і створює model.pkl, vectorizer.pkl
python app.py              # http://127.0.0.1:5000
```

## Висновки
Розділення навчання й використання моделі дозволяє не перенавчати її при кожному запуску
веб-додатку. Навіть проста модель TF-IDF + логістична регресія досягає ~97,6% точності
на задачі виявлення клікбейту.
