# Лабораторна робота №14. FastAPI + Ormar + PostgreSQL у Docker

Модель `Book` без зовнішніх ключів, початкові дані (seed) і ендпоїнти:
- `GET /books/` — усі книги;
- `GET /books/{book_id}` — книга за ID (404, якщо не знайдено).

## Запуск
```bash
docker-compose up --build
# Swagger: http://localhost:8000/docs
```
Якщо порт 5432 зайнятий локальним PostgreSQL, змініть у `docker-compose.yml` на `"5433:5432"`.

> Зафіксовані версії (ormar 0.11.2, pydantic 1.x) працюють на Python 3.10 (як у Dockerfile);
> на Python 3.11+ ця комбінація не запускається.

## Висновки
Docker Compose піднімає базу й застосунок однією командою. Ormar поєднує опис таблиці
(SQLAlchemy) і схему валідації (Pydantic) в одній моделі, а FastAPI автоматично генерує
Swagger-документацію.
