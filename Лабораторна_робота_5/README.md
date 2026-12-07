# Лабораторна робота №6. Робота з файлами

**Мета:** ознайомитися із засобами роботи з файлами в Python.

```bash
python files_lab.py 1              # numbers.txt -> sum_numbers.txt
python files_lab.py 2 3 8 -5 x     # парність чисел з командного рядка -> parity.txt
python files_lab.py 3              # learning_python.txt: читання, перебір рядків, сортування
python files_lab.py 4              # Python -> C, новий каталог lang_C/, істинні/хибні твердження
python files_lab.py 5              # guest_book.txt з часом створення, змін і кожного запису
python files_lab.py 6              # частотний аналіз статті python_article.txt (~3300 слів)
python files_lab.py 7              # статистика marks.csv -> marks_stats.txt
```

Вхідні файли: `numbers.txt`, `learning_python.txt`, `guest_book.txt`, `python_article.txt`,
`marks.csv`. Файл `marks.csv` має формат експорту Moodle (id, ПІБ, час виконання, оцінка,
бали за кожне питання); у репозиторії лежить згенерований приклад — замініть його на свій.
Файли `sum_numbers.txt`, `parity.txt`, `frequency_report.txt`, `marks_stats.txt`, `lang_C/` —
результати роботи програми.

## Висновки
Конструкція `with open(...)` гарантує закриття файлів; модулі `csv`, `os`, `datetime`, `collections.Counter`
спрощують читання табличних даних, створення каталогів, фіксацію часу змін і частотний аналіз.
