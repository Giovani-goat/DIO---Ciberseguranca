"""Testes automatizados da demonstração SQL Injection (somente SQLite em memória)."""
import unittest
from login_vulnerable import create_db as vulnerable_db, authenticate as vulnerable_auth
from login_fixed import create_db as fixed_db, authenticate as fixed_auth


class SQLInjectionLabTests(unittest.TestCase):
    def test_legitimate_login_works_in_both(self):
        self.assertTrue(vulnerable_auth(vulnerable_db(), "admin", "SenhaForte-Lab-123"))
        self.assertTrue(fixed_auth(fixed_db(), "admin", "SenhaForte-Lab-123"))

    def test_wrong_password_fails_in_both(self):
        self.assertFalse(vulnerable_auth(vulnerable_db(), "admin", "incorreta"))
        self.assertFalse(fixed_auth(fixed_db(), "admin", "incorreta"))

    def test_injection_bypasses_vulnerable_login(self):
        self.assertTrue(vulnerable_auth(vulnerable_db(), "admin' --", "qualquer-coisa"))

    def test_same_input_is_rejected_after_parameterization(self):
        self.assertFalse(fixed_auth(fixed_db(), "admin' --", "qualquer-coisa"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
