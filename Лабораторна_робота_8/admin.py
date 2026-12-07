"""Завдання 9c-e. Модуль з класами Privileges та Admin."""
from user import User


class Privileges:
    def __init__(self, privileges=None):
        self.privileges = list(privileges or [
            "Allowed to add message",
            "Allowed to delete users",
            "Allowed to ban users",
        ])

    def show_privileges(self):
        print("Привілеї адміністратора:")
        for p in self.privileges:
            print(" -", p)
        return self.privileges


class Admin(User):
    def __init__(self, first_name, last_name, email, nickname, newsletter=False,
                 privileges=None):
        super().__init__(first_name, last_name, email, nickname, newsletter)
        self.priv = Privileges(privileges)   # екземпляр Privileges як атрибут
