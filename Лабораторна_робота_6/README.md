# Лабораторні роботи №7–8. Класи (ч. 1–2)

## ЛР №7 — `lab7_person/`
- `person.py` — клас `Person` (surname, first_name, nickname, birth_date), розбір дати з рядка
  `"2002-12-31"` у `datetime.date`, методи `get_age()` і `get_fullname()`;
- функція `modifier(filename)` дописує в CSV графи `fullname` (після `name`) і `age` (в кінці).
  Приклад: `contacts.csv` -> `contacts_modified.csv`.

## ЛР №8 — `lab8_classes/`
| Файл | Завдання |
|---|---|
| `bank.py` | 1. `Bank` з приватним `__balance` |
| `coin.py` | 2. `Coin` з `__sideup` і методом `toss()` |
| `car.py` | 3. `Car`: accelerate / brake / get_speed |
| `dogs.py` | 4. `Dog`, породи-нащадки, `Pets` |
| `buffer.py` | 5. `Buffer` — суми п'ятірок, зберігає ≤ 4 елементи |
| `name_error.py` | 6. виняток `NameTooShortError(ValueError)` |
| `roman.py` | 7. `DecimalToRoman`, `RomanToDecimal` |
| `shop.py`, `shop_import.py` | 8. `Shop`, `Discount`, перевірка імпорту |
| `user.py`, `admin.py`, `admin_import.py` | 9. `User`, `Admin`, `Privileges` у різних модулях |

## Запуск
```bash
cd lab7_person && python person.py
cd lab8_classes && python car.py   # аналогічно для інших файлів
```

## Висновки
Класи об'єднують дані та поведінку; приватні атрибути (`__x`) захищають стан від випадкових змін,
наслідування дозволяє повторно використовувати код, а композиція (`Admin.priv = Privileges()`)
краще за наслідування підходить для відношення «має».
