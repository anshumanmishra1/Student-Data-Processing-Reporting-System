
import sys
import unittest
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))

from data_loader import load_csv


class TestProject(unittest.TestCase):

    def test_load_csv(self):
        file_path = PROJECT_ROOT / "data" / "students.csv"

        df = load_csv(file_path)

        self.assertIsNotNone(df)
        self.assertEqual(len(df.columns), 9)

    def test_data_loader_exists(self):
        file_path = PROJECT_ROOT / "data_loader.py"

        self.assertTrue(file_path.exists())


if __name__ == "__main__":
    unittest.main()

