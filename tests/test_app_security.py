"""Testes de interface com Streamlit real; não usam banco ou dados privados."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


class AppAccessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Path(self.temp.name) / "never-create.db"

    def run_app(self, mode, password="short"):
        env = {"APP_MODE": mode, "APP_PASSWORD": password, "DATABASE_URL": f"sqlite:///{self.db.as_posix()}"}
        return patch.dict(os.environ, env, clear=False)

    def assert_no_private_db(self):
        self.assertFalse(self.db.exists())

    def test_demo(self):
        with self.run_app("demo"):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=25).run()
            self.assertFalse(app.exception)
            self.assertEqual(len(app.dataframe), 1)
            self.assertTrue(any("fictícios" in item.value for item in app.info))
            self.assert_no_private_db()

    def test_private_invalid_password_config(self):
        with self.run_app("private"):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=25).run()
            self.assertFalse(app.exception)
            self.assertEqual(len(app.error), 1)
            self.assertEqual(len(app.dataframe), 0)
            self.assert_no_private_db()

    def test_invalid_mode(self):
        with self.run_app("invalid"):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=25).run()
            self.assertFalse(app.exception)
            self.assertEqual(len(app.error), 1)
            self.assertEqual(len(app.dataframe), 0)
            self.assert_no_private_db()

    def test_wrong_password(self):
        with self.run_app("private", "only-used-by-test-2027"):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=25).run()
            self.assertFalse(app.exception)
            app.text_input[0].set_value("wrong")
            app.button[0].click().run()
            self.assertTrue(any("incorreta" in item.value for item in app.error))
            self.assert_no_private_db()


if __name__ == "__main__":
    unittest.main()
