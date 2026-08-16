import unittest
from src.main import analyze

class FunctionalTest(unittest.TestCase):
    def test_report_has_real_values(self):
        report = analyze()
        self.assertGreater(report["rows"], 0)
        self.assertGreater(report["total"], 0)
        self.assertLessEqual(report["average"], report["total"])

if __name__ == "__main__":
    unittest.main()
