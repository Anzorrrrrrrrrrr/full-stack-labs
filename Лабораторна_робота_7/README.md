# Лабораторна робота №9. Класи (ч. 3): множинне наслідування та міксини

| Файл | Завдання |
|---|---|
| `alphabet.py` | 1. `Alphabet`, `EngAlphabet` (приватний статичний атрибут, статичний метод) |
| `human_house.py` | 2. `Human`, `House`, `SmallHouse` (приватний метод `__make_deal`) |
| `apples.py` | 3. `Apple`, `AppleTree`, `Gardener` |
| `kmr.py` | 4. `KmrCsv`, `Statistic`, `Plots` → `KmrWork(KmrCsv, Statistic, Plots)` |

Дані КМР: `data/kmr1.csv`, `data/kmr2.csv` (згенеровані приклади у форматі експорту Moodle).
Результати: `results/` — гістограми `.png` (створюються при запуску `kmr.py`) і `compare_kmr1_kmr2.txt`.

## Запуск
```bash
pip install matplotlib
python alphabet.py && python human_house.py && python apples.py && python kmr.py
```

## Висновки
Міксини `Statistic` і `Plots` не мають власного стану й додають класу `KmrWork` окремі
можливості; порядок базових класів визначає MRO. Статичні та класові методи зручні для
довідкових функцій і для операцій над кількома екземплярами (порівняння двох КМР).
