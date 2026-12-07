# Додаємо батьківську папку в sys.path, щоб імпортувати shop/user/admin
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
