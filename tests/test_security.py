import unittest
from unittest.mock import patch

import security
import storage
from views.demo import dados_demo


class SecurityTests(unittest.TestCase):
    def test_missing_password_fails_closed(self):
        with patch.object(security, "cfg", side_effect=lambda name, default=None: default):
            self.assertEqual(security.app_mode(), "private")
            self.assertIsNone(security.configured_password())
            self.assertFalse(security.session_authorized({"_auth": True}, None))
            with self.assertRaises(RuntimeError):
                storage.get_store()

    def test_wrong_mode_fails_closed(self):
        with patch.object(security, "cfg", return_value="invalid"):
            with self.assertRaises(ValueError):
                security.app_mode()

    def test_password_requires_length_and_not_whitespace(self):
        for invalid in ("", "short", " "*12, "x"*257):
            with patch.object(security, "cfg", return_value=invalid):
                self.assertIsNone(security.configured_password())

    def test_valid_password_and_rotation(self):
        old = "only-used-by-test-2027"
        new = "new-only-for-test-2027"
        state = {"_auth_token": security.fingerprint(old)}
        self.assertTrue(security.verify_password(old, old))
        self.assertFalse(security.verify_password("invalid", old))
        self.assertTrue(security.session_authorized(state, old))
        self.assertFalse(security.session_authorized(state, new))
        self.assertFalse(security.session_authorized({"_auth": True}, old))

    def test_demo_denies_storage_even_if_database_configured(self):
        def cfg(name, default=None):
            return {"APP_MODE": "demo", "APP_PASSWORD": "only-used-by-test-2027",
                    "DATABASE_URL": "sqlite:///never-create.db"}.get(name, default)
        with patch.object(security, "cfg", side_effect=cfg), patch.object(storage, "_store_for_url") as store:
            with self.assertRaises(RuntimeError):
                storage.get_store()
            store.assert_not_called()

    def test_demo_data_entirely_fictitious(self):
        df = dados_demo()
        self.assertTrue(df["Ativo fictício"].str.startswith("DEMO-").all())
        self.assertEqual(len(df), 3)
        self.assertEqual(df["Investido"].sum(), 6600)
        self.assertEqual(df["Valor simulado"].sum(), 7160)


if __name__ == "__main__":
    unittest.main()
