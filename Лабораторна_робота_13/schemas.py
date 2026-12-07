"""Pydantic-схеми для валідації вхідних даних.
Update-схеми мають усі поля None за замовчуванням — так реалізуємо PATCH."""
from datetime import date
from typing import Optional

from pydantic import BaseModel, Field

CURRENT_YEAR = date.today().year


class HumanCreate(BaseModel):
    name: str = Field(max_length=50, min_length=1)
    surname: str = Field(max_length=50, min_length=1)
    age: int = Field(ge=0, le=150)


class HumanUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50, min_length=1)
    surname: Optional[str] = Field(None, max_length=50, min_length=1)
    age: Optional[int] = Field(None, ge=0, le=150)


class DogCreate(BaseModel):
    name: str = Field(max_length=50, min_length=1)
    age: int = Field(ge=0, le=40)
    is_male: bool
    owner: Optional[int] = None


class DogUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=50, min_length=1)
    age: Optional[int] = Field(None, ge=0, le=40)
    is_male: Optional[bool] = None
    owner: Optional[int] = None


class AuthorCreate(BaseModel):
    full_name: str = Field(max_length=100, min_length=2)
    country: Optional[str] = Field(None, max_length=60)
    birth_year: Optional[int] = Field(None, ge=0, le=CURRENT_YEAR)


class AuthorUpdate(BaseModel):
    full_name: Optional[str] = Field(None, max_length=100, min_length=2)
    country: Optional[str] = Field(None, max_length=60)
    birth_year: Optional[int] = Field(None, ge=0, le=CURRENT_YEAR)


class GenreCreate(BaseModel):
    name: str = Field(max_length=50, min_length=2)


class BookCreate(BaseModel):
    title: str = Field(max_length=100, min_length=1)
    description: str = ""
    published_year: int = Field(ge=0, le=CURRENT_YEAR)
    author: Optional[int] = None


class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=100, min_length=1)
    description: Optional[str] = None
    published_year: Optional[int] = Field(None, ge=0, le=CURRENT_YEAR)
    author: Optional[int] = None


class ReviewCreate(BaseModel):
    reviewer: str = Field(max_length=50, min_length=1)
    rating: int = Field(ge=1, le=5)
    text: str = ""
    book: int


class ReviewUpdate(BaseModel):
    reviewer: Optional[str] = Field(None, max_length=50, min_length=1)
    rating: Optional[int] = Field(None, ge=1, le=5)
    text: Optional[str] = None
