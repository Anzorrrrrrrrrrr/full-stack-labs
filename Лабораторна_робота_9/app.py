"""
Лабораторна робота №11. Робота з Flask.
Сайт музичного гурту «Карпатський Вітер»: головна, про проект, історія гурту,
сторінки альбомів; додавання/редагування/видалення альбомів — лише для
авторизованих користувачів.
"""
import os
import sqlite3
from functools import wraps

from flask import (Flask, abort, flash, g, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")
DB_PATH = os.environ.get("DB_PATH", os.path.join(app.root_path, "band.db"))


# ------------------------- База даних (SQLite) -------------------------
def get_db():
    """Одне з'єднання з БД на запит."""
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Створює таблиці та початкові дані, якщо їх ще немає."""
    db = sqlite3.connect(DB_PATH)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS albums (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            year INTEGER NOT NULL,
            cover_url TEXT,
            description TEXT,
            tracks TEXT);
    """)
    if db.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        db.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                   (os.environ.get("ADMIN_USER", "admin"),
                    generate_password_hash(os.environ.get("ADMIN_PASSWORD", "admin123"))))
    if db.execute("SELECT COUNT(*) FROM albums").fetchone()[0] == 0:
        db.executemany(
            "INSERT INTO albums (title, year, description, tracks) VALUES (?, ?, ?, ?)",
            [("Перший подих", 2015, "Дебютний альбом: акустика, фолк і багато гір.",
              "Світанок\nПолонина\nВітер у кронах\nДорога додому"),
             ("Нічна Говерла", 2018, "Важчий звук, електрогітари та трембіти.",
              "Говерла\nЗорі над Чорногорою\nТрембіта\nОстанній потяг"),
             ("Відлуння", 2023, "Зрілий альбом про пам'ять, дім і надію.",
              "Відлуння\nКолискова\nПісля дощу\nМи повернемось\nСвітло")])
    db.commit()
    db.close()


# ------------------------- Авторизація -------------------------
def login_required(view):
    """Декоратор: пускає лише авторизованих користувачів."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user"):
            flash("Увійдіть, щоб виконати цю дію.", "warning")
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


@app.context_processor
def inject_albums():
    """Список альбомів доступний у всіх шаблонах (для меню)."""
    return {"nav_albums": get_db().execute(
        "SELECT id, title FROM albums ORDER BY year").fetchall()}


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = get_db().execute("SELECT * FROM users WHERE username = ?",
                                (request.form["username"],)).fetchone()
        if user and check_password_hash(user["password_hash"], request.form["password"]):
            session["user"] = user["username"]
            flash(f"Вітаємо, {user['username']}!", "success")
            return redirect(request.args.get("next") or url_for("index"))
        flash("Невірний логін або пароль.", "danger")
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]
        if len(username) < 3 or len(password) < 6:
            flash("Логін — від 3 символів, пароль — від 6.", "danger")
        else:
            try:
                get_db().execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                                 (username, generate_password_hash(password)))
                get_db().commit()
                flash("Реєстрація успішна, увійдіть.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("Такий користувач вже існує.", "danger")
    return render_template("register.html")


@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Ви вийшли з акаунта.", "info")
    return redirect(url_for("index"))


# ------------------------- Сторінки -------------------------
@app.route("/")
def index():
    albums = get_db().execute("SELECT * FROM albums ORDER BY year DESC").fetchall()
    return render_template("index.html", albums=albums)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/history")
def history():
    return render_template("history.html")


def get_album(album_id):
    album = get_db().execute("SELECT * FROM albums WHERE id = ?", (album_id,)).fetchone()
    if album is None:
        abort(404)
    return album


@app.route("/album/<int:album_id>")
def album(album_id):
    return render_template("album.html", album=get_album(album_id))


def album_form_data():
    """Зчитування та перевірка даних форми альбому."""
    title = request.form.get("title", "").strip()
    year = request.form.get("year", "").strip()
    if not title or not year.isdigit():
        return None
    return (title, int(year), request.form.get("cover_url", "").strip(),
            request.form.get("description", "").strip(),
            request.form.get("tracks", "").strip())


@app.route("/album/new", methods=["GET", "POST"])
@login_required
def album_create():
    if request.method == "POST":
        data = album_form_data()
        if data is None:
            flash("Вкажіть назву і рік (число).", "danger")
        else:
            cur = get_db().execute(
                "INSERT INTO albums (title, year, cover_url, description, tracks) "
                "VALUES (?, ?, ?, ?, ?)", data)
            get_db().commit()
            flash("Альбом додано.", "success")
            return redirect(url_for("album", album_id=cur.lastrowid))
    return render_template("album_form.html", album=None)


@app.route("/album/<int:album_id>/edit", methods=["GET", "POST"])
@login_required
def album_edit(album_id):
    album_row = get_album(album_id)
    if request.method == "POST":
        data = album_form_data()
        if data is None:
            flash("Вкажіть назву і рік (число).", "danger")
        else:
            get_db().execute(
                "UPDATE albums SET title=?, year=?, cover_url=?, description=?, tracks=? "
                "WHERE id=?", data + (album_id,))
            get_db().commit()
            flash("Альбом оновлено.", "success")
            return redirect(url_for("album", album_id=album_id))
    return render_template("album_form.html", album=album_row)


@app.route("/album/<int:album_id>/delete", methods=["POST"])
@login_required
def album_delete(album_id):
    get_album(album_id)
    get_db().execute("DELETE FROM albums WHERE id = ?", (album_id,))
    get_db().commit()
    flash("Альбом видалено.", "info")
    return redirect(url_for("index"))


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


init_db()

if __name__ == "__main__":
    app.run(debug=True)
