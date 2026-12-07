"""
Лабораторна робота 14. Самостійна робота, варіант 4 — Clickbait Detection.
Навчання моделі: TF-IDF + логістична регресія. Запускається один раз;
результат — файли model.pkl та vectorizer.pkl.
"""
import gzip
import os
import pickle
import re
import urllib.request

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split


def clean_text(text):
    """Нижній регістр, заміна посилань/e-mail, лише латинські літери та цифри."""
    text = str(text).lower()
    text = re.sub(r"http\S+", " url ", text)
    text = re.sub(r"\S+@\S+", " email ", text)
    text = re.sub(r"[^a-z0-9 ]", " ", text)   # цифри важливі для клікбейту ("17 reasons")
    return re.sub(r"\s+", " ", text).strip()


DATA_FILE = "clickbait_data.csv"
SOURCE = "https://raw.githubusercontent.com/bhargaviparanjape/clickbait/master/dataset/"


def download_dataset():
    """Якщо clickbait_data.csv відсутній — збираємо його з першоджерела
    (Chakraborty et al., 2016; той самий набір, що й на Kaggle)."""
    if os.path.exists(DATA_FILE):
        return
    print("Завантаження датасету...")
    rows = []
    for name, label in (("clickbait_data.gz", 1), ("non_clickbait_data.gz", 0)):
        with urllib.request.urlopen(SOURCE + name) as resp:
            text = gzip.decompress(resp.read()).decode("utf-8")
        rows += [(line.strip(), label) for line in text.splitlines() if line.strip()]
    pd.DataFrame(rows, columns=["headline", "clickbait"]).to_csv(DATA_FILE, index=False)


def main():
    download_dataset()
    # 1. Завантаження датасету (колонки як у Kaggle: headline, clickbait)
    df = pd.read_csv("clickbait_data.csv")
    df.columns = ["message", "label"]
    df["message"] = df["message"].apply(clean_text)
    print("Розмір датасету:", df.shape, "| баланс класів:", df["label"].value_counts().to_dict())

    # 2. Розбиття на train/test (80/20)
    X_train, X_test, y_train, y_test = train_test_split(
        df["message"], df["label"], test_size=0.2, random_state=42, stratify=df["label"])

    # 3. Векторизація. Стоп-слова НЕ видаляємо: "you", "this", "will" —
    #    типові ознаки клікбейт-заголовків.
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # 4. Навчання моделі
    model = LogisticRegression(max_iter=1000, C=5)
    model.fit(X_train_vec, y_train)
    print("Accuracy:", round(model.score(X_test_vec, y_test), 4))
    print(classification_report(y_test, model.predict(X_test_vec),
                                target_names=["not clickbait", "clickbait"]))

    # 5. Збереження
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
    print("Модель і векторизатор збережено!")


if __name__ == "__main__":
    main()
