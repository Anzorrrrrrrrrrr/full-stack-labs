"""Завдання 9. Модуль з класом User."""


class User:
    def __init__(self, first_name, last_name, email, nickname, newsletter=False):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email                  # поштова адреса
        self.nickname = nickname            # нікнейм на сайті
        self.newsletter = newsletter        # згода на розсилку новин
        self.login_attempts = 0

    def describe_user(self):
        text = (f"{self.first_name} {self.last_name} ({self.nickname}), {self.email}, "
                f"розсилка: {'так' if self.newsletter else 'ні'}")
        print(text)
        return text

    def greeting_user(self):
        text = f"Вітаємо, {self.first_name}! Раді бачити вас на форумі."
        print(text)
        return text

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


if __name__ == "__main__":
    users = [User("Олена", "Ткачук", "olena@example.com", "olenka", True),
             User("Андрій", "Мельник", "andrii@example.com", "andr", False)]
    for u in users:
        u.describe_user()
        u.greeting_user()
    u = users[0]
    for _ in range(3):
        u.increment_login_attempts()
    print("login_attempts:", u.login_attempts)
    u.reset_login_attempts()
    print("login_attempts:", u.login_attempts)
