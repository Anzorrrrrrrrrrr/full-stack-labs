"""
Веб-додаток Flask, що використовує навчену модель для виявлення клікбейту.
Перед запуском виконайте: python train_model.py
"""
import pickle

from flask import Flask, render_template, request

from train_model import clean_text

app = Flask(__name__)

# Завантажуємо модель і векторизатор один раз при старті
with open("model.pkl", "rb") as f:
    model = pickle.load(f)
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    text = request.form.get("message", "").strip()
    if not text:
        return render_template("index.html", error="Введіть заголовок для перевірки")
    vector = vectorizer.transform([clean_text(text)])
    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector)[0][prediction] * 100
    result = "CLICKBAIT" if prediction == 1 else "NOT CLICKBAIT"
    return render_template("index.html", message=text, result=result,
                           probability=f"{probability:.1f}")


if __name__ == "__main__":
    app.run(debug=True)
