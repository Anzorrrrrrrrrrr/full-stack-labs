"""Тести API на SQLite (запуск: DATABASE_URL=sqlite:///./test.db pytest)."""
import os
import sys

os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from main import app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    if os.path.exists("test.db"):
        os.remove("test.db")
    with TestClient(app) as c:
        yield c
    os.remove("test.db")


def test_seed_books_have_authors(client):
    books = client.get("/books/").json()
    assert len(books) == 3
    assert books[0]["author"]["full_name"] == "George Orwell"
    assert {g["name"] for g in books[0]["genres"]} == {"Dystopia", "Classic"}


def test_author_crud(client):
    r = client.post("/authors/", json={"full_name": "Ліна Костенко", "country": "Україна",
                                       "birth_year": 1930})
    assert r.status_code == 201
    aid = r.json()["id"]
    assert client.patch(f"/authors/{aid}", json={"country": "Ukraine"}).json()["country"] == "Ukraine"
    r = client.post("/books/", json={"title": "Маруся Чурай", "published_year": 1979, "author": aid})
    assert r.status_code == 201
    bid = r.json()["id"]
    author = client.get(f"/authors/{aid}").json()
    assert [b["title"] for b in author["books"]] == ["Маруся Чурай"]
    assert client.delete(f"/authors/{aid}").status_code == 204
    assert client.get(f"/books/{bid}").json()["author"] is None
    assert client.get(f"/authors/{aid}").status_code == 404


def test_book_with_missing_author(client):
    r = client.post("/books/", json={"title": "X", "published_year": 2000, "author": 999})
    assert r.status_code == 422


def test_validation(client):
    assert client.post("/books/", json={"title": "", "published_year": 2000}).status_code == 422
    assert client.post("/reviews/", json={"reviewer": "A", "rating": 9, "book": 1}).status_code == 422


def test_genres_m2m(client):
    gid = client.post("/genres/", json={"name": "Romance"}).json()["id"]
    assert client.post("/genres/", json={"name": "Romance"}).status_code == 409
    book = client.post("/books/3/genres/%d" % gid).json()
    assert "Romance" in [g["name"] for g in book["genres"]]
    assert client.delete(f"/books/3/genres/{gid}").status_code == 204
    assert "Romance" not in [g["name"] for g in client.get("/books/3").json()["genres"]]


def test_reviews_and_cascade(client):
    bid = client.post("/books/", json={"title": "Temp", "published_year": 2020}).json()["id"]
    rid = client.post("/reviews/", json={"reviewer": "Ivan", "rating": 4, "text": "ok",
                                          "book": bid}).json()["id"]
    assert client.patch(f"/reviews/{rid}", json={"rating": 5}).json()["rating"] == 5
    assert len(client.get(f"/reviews/?book_id={bid}").json()) == 1
    assert client.delete(f"/books/{bid}").status_code == 204
    assert client.get(f"/reviews/{rid}").status_code == 404


def test_human_dog(client):
    hid = client.post("/human/", json={"name": "Ivan", "surname": "Petrenko", "age": 30}).json()["id"]
    r = client.post("/dog/", json={"name": "Rex", "age": 3, "is_male": True, "owner": hid})
    assert r.status_code == 201
    did = r.json()["id"]
    assert client.get(f"/dog/{did}").json()["owner"]["name"] == "Ivan"
    assert client.post("/dog/", json={"name": "Bim", "age": 3, "is_male": True,
                                      "owner": 777}).status_code == 422
    assert client.patch(f"/dog/{did}", json={"age": 4}).json()["age"] == 4
    assert client.delete(f"/human/{hid}").status_code == 204
    assert client.get(f"/dog/{did}").json()["owner"] is None
    assert client.delete(f"/dog/{did}").status_code == 204
