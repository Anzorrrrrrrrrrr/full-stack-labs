"""Ormar-моделі. Book — модель з ЛР №14, решта — нові моделі з зовнішніми ключами."""
from typing import List, Optional

import ormar

from database import database, metadata


class BaseMeta(ormar.ModelMeta):
    database = database
    metadata = metadata


# ---------- Моделі з методички: людина та собака ----------
class Human(ormar.Model):
    class Meta(BaseMeta):
        tablename = "human"

    # Integer замість BigInteger: автоінкремент працює і в PostgreSQL, і в SQLite (тести)
    id: int = ormar.Integer(primary_key=True)
    name: str = ormar.String(max_length=50)
    surname: str = ormar.String(max_length=50)
    age: int = ormar.Integer(minimum=0)


class Dog(ormar.Model):
    class Meta(BaseMeta):
        tablename = "dog"

    id: int = ormar.Integer(primary_key=True)
    name: str = ormar.String(max_length=50)
    age: int = ormar.Integer(minimum=0)
    is_male: bool = ormar.Boolean()
    # зовнішній ключ на Human; при видаленні власника собака лишається без нього
    owner: Optional[Human] = ormar.ForeignKey(Human, nullable=True, ondelete="SET NULL")


# ---------- Самостійна робота: розширення Books API ----------
class Author(ormar.Model):
    class Meta(BaseMeta):
        tablename = "authors"

    id: int = ormar.Integer(primary_key=True)
    full_name: str = ormar.String(max_length=100)
    country: Optional[str] = ormar.String(max_length=60, nullable=True)
    birth_year: Optional[int] = ormar.Integer(nullable=True)


class Genre(ormar.Model):
    class Meta(BaseMeta):
        tablename = "genres"

    id: int = ormar.Integer(primary_key=True)
    name: str = ormar.String(max_length=50, unique=True)


class Book(ormar.Model):
    class Meta(BaseMeta):
        tablename = "books"

    id: int = ormar.Integer(primary_key=True)
    title: str = ormar.String(max_length=100)
    description: str = ormar.Text()
    published_year: int = ormar.Integer()
    # один-до-багатьох: автор має багато книг
    author: Optional[Author] = ormar.ForeignKey(Author, nullable=True, ondelete="SET NULL",
                                                related_name="books")
    # багато-до-багатьох: книга має кілька жанрів, жанр — багато книг
    genres: Optional[List[Genre]] = ormar.ManyToMany(Genre, related_name="books")


class Review(ormar.Model):
    class Meta(BaseMeta):
        tablename = "reviews"

    id: int = ormar.Integer(primary_key=True)
    reviewer: str = ormar.String(max_length=50)
    rating: int = ormar.Integer(minimum=1, maximum=5)
    text: str = ormar.Text()
    # відгуки видаляються разом з книгою
    book: Optional[Book] = ormar.ForeignKey(Book, nullable=False, ondelete="CASCADE",
                                            related_name="reviews")
