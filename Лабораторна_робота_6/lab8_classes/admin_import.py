"""Завдання 9e. Перевірка роботи модулів user.py та admin.py."""
from admin import Admin

admin = Admin("Максим", "Коваль", "admin@example.com", "root", True)
admin.describe_user()
admin.priv.show_privileges()
