"""
Лабораторна робота №15. FastAPI + Ormar з зовнішніми ключами.
Розширення Books API з ЛР №14: автори (FK), жанри (M2M), відгуки (FK),
а також моделі Human/Dog з методички. Повний CRUD для кожної моделі.
"""
import nest_asyncio
from fastapi import FastAPI, HTTPException, Response
from ormar.exceptions import NoMatch
from sqlalchemy.exc import IntegrityError

from database import database, engine, metadata
from models import Author, Book, Dog, Genre, Human, Review
from schemas import (AuthorCreate, AuthorUpdate, BookCreate, BookUpdate, DogCreate,
                     DogUpdate, GenreCreate, HumanCreate, HumanUpdate, ReviewCreate,
                     ReviewUpdate)

app = FastAPI(title="Books API v2 (foreign keys)")
app.state.database = database
nest_asyncio.apply()


# ------------------------- Запуск / зупинка -------------------------
async def seed_data():
    """Початкові дані (як у ЛР №14) + автори, жанри, відгук."""
    if await Book.objects.count() > 0:
        return
    orwell = await Author.objects.create(full_name="George Orwell", country="UK", birth_year=1903)
    lee = await Author.objects.create(full_name="Harper Lee", country="USA", birth_year=1926)
    fitz = await Author.objects.create(full_name="F. Scott Fitzgerald", country="USA",
                                       birth_year=1896)
    dystopia = await Genre.objects.create(name="Dystopia")
    classic = await Genre.objects.create(name="Classic")
    b1 = await Book.objects.create(title="1984", description="Dystopian novel",
                                   published_year=1949, author=orwell)
    b2 = await Book.objects.create(title="To Kill a Mockingbird", description="Classic novel",
                                   published_year=1960, author=lee)
    b3 = await Book.objects.create(title="The Great Gatsby",
                                   description="Novel by F. Scott Fitzgerald",
                                   published_year=1925, author=fitz)
    await b1.genres.add(dystopia)
    for b in (b1, b2, b3):
        await b.genres.add(classic)
    await Review.objects.create(reviewer="Olena", rating=5, text="Must read", book=b1)


@app.on_event("startup")
async def startup():
    database_ = app.state.database
    metadata.create_all(engine)
    if not database_.is_connected:
        await database_.connect()
    await seed_data()


@app.on_event("shutdown")
async def shutdown():
    database_ = app.state.database
    if database_.is_connected:
        await database_.disconnect()


# ------------------------- Допоміжні функції -------------------------
async def get_or_404(model, obj_id, name):
    try:
        return await model.objects.get(id=obj_id)
    except NoMatch:
        raise HTTPException(status_code=404, detail=f"{name} with id {obj_id} not found!")


async def check_fk(model, obj_id, name):
    """Перевірка цілісності: пов'язаний об'єкт має існувати."""
    if obj_id is not None and not await model.objects.filter(id=obj_id).exists():
        raise HTTPException(status_code=422, detail=f"{name} with id {obj_id} does not exist")


def conflict(e):
    return HTTPException(status_code=409, detail=f"Integrity error: {e.__class__.__name__}")


# ------------------------- Human -------------------------
@app.get("/human/", tags=["Human"])
async def get_humans():
    return await Human.objects.all()


@app.get("/human/{id}", tags=["Human"])
async def get_human_by_id(id: int):
    return await get_or_404(Human, id, "Human")


@app.post("/human/", status_code=201, tags=["Human"])
async def create_human(human: HumanCreate):
    return await Human(**human.dict()).save()


@app.patch("/human/{id}", tags=["Human"])
async def update_human(id: int, human: HumanUpdate):
    db_human = await get_or_404(Human, id, "Human")
    return await db_human.update(**human.dict(exclude_unset=True))


@app.delete("/human/{id}", tags=["Human"])
async def delete_human(id: int):
    await get_or_404(Human, id, "Human")
    # спочатку «відв'язуємо» собак (працює однаково для SQLite і PostgreSQL)
    await Dog.objects.filter(owner=id).update(owner=None)
    await Human.objects.delete(id=id)
    return Response(status_code=204)


# ------------------------- Dog -------------------------
@app.get("/dog/", tags=["Dog"])
async def get_dogs():
    return await Dog.objects.select_related("owner").all()


@app.get("/dog/{id}", tags=["Dog"])
async def get_dog_by_id(id: int):
    await get_or_404(Dog, id, "Dog")
    return await Dog.objects.select_related("owner").get(id=id)


@app.post("/dog/", status_code=201, tags=["Dog"])
async def create_dog(dog: DogCreate):
    await check_fk(Human, dog.owner, "Human")
    try:
        return await Dog(**dog.dict()).save()
    except IntegrityError as e:
        raise conflict(e)


@app.patch("/dog/{id}", tags=["Dog"])
async def update_dog(id: int, dog: DogUpdate):
    db_dog = await get_or_404(Dog, id, "Dog")
    data = dog.dict(exclude_unset=True)
    if "owner" in data:
        await check_fk(Human, data["owner"], "Human")
    return await db_dog.update(**data)


@app.delete("/dog/{id}", tags=["Dog"])
async def delete_dog(id: int):
    await get_or_404(Dog, id, "Dog")
    await Dog.objects.delete(id=id)
    return Response(status_code=204)


# ------------------------- Author -------------------------
@app.get("/authors/", tags=["Authors"])
async def get_authors():
    return await Author.objects.all()


@app.get("/authors/{id}", tags=["Authors"])
async def get_author(id: int):
    await get_or_404(Author, id, "Author")
    return await Author.objects.select_related("books").get(id=id)


@app.post("/authors/", status_code=201, tags=["Authors"])
async def create_author(author: AuthorCreate):
    return await Author(**author.dict()).save()


@app.patch("/authors/{id}", tags=["Authors"])
async def update_author(id: int, author: AuthorUpdate):
    db_author = await get_or_404(Author, id, "Author")
    return await db_author.update(**author.dict(exclude_unset=True))


@app.delete("/authors/{id}", tags=["Authors"])
async def delete_author(id: int):
    await get_or_404(Author, id, "Author")
    await Book.objects.filter(author=id).update(author=None)
    await Author.objects.delete(id=id)
    return Response(status_code=204)


# ------------------------- Genre -------------------------
@app.get("/genres/", tags=["Genres"])
async def get_genres():
    return await Genre.objects.all()


@app.post("/genres/", status_code=201, tags=["Genres"])
async def create_genre(genre: GenreCreate):
    if await Genre.objects.filter(name=genre.name).exists():
        raise HTTPException(status_code=409, detail=f"Genre '{genre.name}' already exists")
    return await Genre(**genre.dict()).save()


@app.delete("/genres/{id}", tags=["Genres"])
async def delete_genre(id: int):
    genre = await get_or_404(Genre, id, "Genre")
    await genre.books.clear()          # прибираємо зв'язки M2M
    await genre.delete()
    return Response(status_code=204)


# ------------------------- Book -------------------------
@app.get("/books/", tags=["Books"])
async def get_all_books():
    return await Book.objects.select_related(["author", "genres"]).all()


@app.get("/books/{book_id}", tags=["Books"])
async def get_book_by_id(book_id: int):
    await get_or_404(Book, book_id, "Book")
    return await Book.objects.select_related(["author", "genres", "reviews"]).get(id=book_id)


@app.post("/books/", status_code=201, tags=["Books"])
async def create_book(book: BookCreate):
    await check_fk(Author, book.author, "Author")
    return await Book(**book.dict()).save()


@app.patch("/books/{book_id}", tags=["Books"])
async def update_book(book_id: int, book: BookUpdate):
    db_book = await get_or_404(Book, book_id, "Book")
    data = book.dict(exclude_unset=True)
    if "author" in data:
        await check_fk(Author, data["author"], "Author")
    return await db_book.update(**data)


@app.delete("/books/{book_id}", tags=["Books"])
async def delete_book(book_id: int):
    book = await get_or_404(Book, book_id, "Book")
    await Review.objects.filter(book=book_id).delete()
    await book.genres.clear()
    await book.delete()
    return Response(status_code=204)


@app.post("/books/{book_id}/genres/{genre_id}", tags=["Books"])
async def add_genre_to_book(book_id: int, genre_id: int):
    book = await get_or_404(Book, book_id, "Book")
    genre = await get_or_404(Genre, genre_id, "Genre")
    await book.load_all()
    if genre.id not in [g.id for g in book.genres]:
        await book.genres.add(genre)
    return await Book.objects.select_related(["author", "genres"]).get(id=book_id)


@app.delete("/books/{book_id}/genres/{genre_id}", tags=["Books"])
async def remove_genre_from_book(book_id: int, genre_id: int):
    book = await get_or_404(Book, book_id, "Book")
    genre = await get_or_404(Genre, genre_id, "Genre")
    await book.load_all()
    if genre.id in [g.id for g in book.genres]:
        await book.genres.remove(genre)
    return Response(status_code=204)


# ------------------------- Review -------------------------
@app.get("/reviews/", tags=["Reviews"])
async def get_reviews(book_id: int = None):
    qs = Review.objects.select_related("book")
    if book_id is not None:
        qs = qs.filter(book=book_id)
    return await qs.all()


@app.get("/reviews/{id}", tags=["Reviews"])
async def get_review(id: int):
    await get_or_404(Review, id, "Review")
    return await Review.objects.select_related("book").get(id=id)


@app.post("/reviews/", status_code=201, tags=["Reviews"])
async def create_review(review: ReviewCreate):
    await check_fk(Book, review.book, "Book")
    return await Review(**review.dict()).save()


@app.patch("/reviews/{id}", tags=["Reviews"])
async def update_review(id: int, review: ReviewUpdate):
    db_review = await get_or_404(Review, id, "Review")
    return await db_review.update(**review.dict(exclude_unset=True))


@app.delete("/reviews/{id}", tags=["Reviews"])
async def delete_review(id: int):
    await get_or_404(Review, id, "Review")
    await Review.objects.delete(id=id)
    return Response(status_code=204)
