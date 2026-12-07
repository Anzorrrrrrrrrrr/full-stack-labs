"""Unit-тести для класів User, Admin, Privileges (завдання 9 з ЛР №8)."""
import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from user import User  # noqa: E402
from admin import Admin, Privileges  # noqa: E402


def silent(func, *args):
    """Виклик функції без виведення в консоль; повертає (результат, вивід)."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        result = func(*args)
    return result, buf.getvalue()


class TestUser(unittest.TestCase):
    def setUp(self):
        self.user = User("Олена", "Ткачук", "olena@example.com", "olenka", True)

    def test_attributes(self):
        self.assertEqual(self.user.first_name, "Олена")
        self.assertEqual(self.user.last_name, "Ткачук")
        self.assertEqual(self.user.email, "olena@example.com")
        self.assertEqual(self.user.nickname, "olenka")
        self.assertTrue(self.user.newsletter)

    def test_describe_user_contains_full_name(self):
        result, out = silent(self.user.describe_user)
        self.assertIn("Олена Ткачук", result)
        self.assertIn("Олена Ткачук", out)

    def test_greeting(self):
        result, _ = silent(self.user.greeting_user)
        self.assertIn("Олена", result)

    def test_login_attempts_default(self):
        self.assertEqual(self.user.login_attempts, 0)

    def test_increment_login_attempts(self):
        for _ in range(3):
            self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 3)

    def test_reset_login_attempts(self):
        self.user.increment_login_attempts()
        self.user.reset_login_attempts()
        self.assertEqual(self.user.login_attempts, 0)

    def test_users_independent(self):
        other = User("Андрій", "Мельник", "a@example.com", "andr")
        self.user.increment_login_attempts()
        self.assertEqual(other.login_attempts, 0)
        self.assertFalse(other.newsletter)


class TestAdmin(unittest.TestCase):
    def setUp(self):
        self.admin = Admin("Максим", "Коваль", "admin@example.com", "root")

    def test_is_user(self):
        self.assertIsInstance(self.admin, User)

    def test_priv_attribute(self):
        self.assertIsInstance(self.admin.priv, Privileges)

    def test_show_privileges(self):
        result, out = silent(self.admin.priv.show_privileges)
        self.assertIn("Allowed to ban users", result)
        self.assertIn("Allowed to delete users", out)

    def test_custom_privileges(self):
        admin = Admin("A", "B", "c@d.e", "x", privileges=["Allowed to edit"])
        self.assertEqual(admin.priv.privileges, ["Allowed to edit"])

    def test_privileges_not_shared(self):
        other = Admin("X", "Y", "x@y.z", "xy")
        self.admin.priv.privileges.append("Allowed to sleep")
        self.assertNotIn("Allowed to sleep", other.priv.privileges)

    def test_admin_inherits_login_methods(self):
        self.admin.increment_login_attempts()
        self.assertEqual(self.admin.login_attempts, 1)


if __name__ == "__main__":
    unittest.main()
