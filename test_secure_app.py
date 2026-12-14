
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from secure_app import authenticate, calculate, generate_report, load_user_data


class TestSecureApp(unittest.TestCase):

    def setUp(self):
        self.reports_dir = Path(__file__).parent / "reports"
        self.reports_dir.mkdir(exist_ok=True)

        self.test_file = self.reports_dir / "test_report.txt"
        self.test_file.write_text("Test report content", encoding="utf-8")

    def tearDown(self):
        if self.test_file.exists():
            self.test_file.unlink()

    def test_authentication_without_password_hash(self):
        with patch("secure_app.APP_PASSWORD_HASH", ""):
            self.assertFalse(authenticate("any-password"))

    def test_safe_calculation(self):
        self.assertEqual(calculate("42"), 42)

    def test_rejects_unsafe_expression(self):
        result = calculate("__import__('os').system('echo unsafe')")
        self.assertEqual(result, "Invalid expression")

    def test_reads_allowed_report(self):
        result = generate_report("test_report.txt")
        self.assertEqual(result, "Test report content")

    def test_blocks_path_traversal(self):
        result = generate_report("../vulnerable_app.py")
        self.assertEqual(result, "Access denied")

    def test_loads_json_data(self):
        data_file = self.reports_dir / "test_data.json"

        try:
            data_file.write_text(
                json.dumps({"username": "student"}),
                encoding="utf-8"
            )

            result = load_user_data(str(data_file))
            self.assertEqual(result, {"username": "student"})
        finally:
            if data_file.exists():
                data_file.unlink()


if __name__ == "__main__":
    unittest.main(verbosity=2)
