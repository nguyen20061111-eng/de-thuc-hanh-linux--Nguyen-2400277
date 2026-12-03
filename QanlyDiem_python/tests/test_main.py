import unittest
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

from main import tinh_diem_trung_binh, xep_loai


class TestMain(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(
            tinh_diem_trung_binh(8.0, 6.0),
            7.0
        )

    def test_xep_loai_gioi(self):
        self.assertEqual(
            xep_loai(8.5),
            "Giỏi"
        )


if __name__ == "__main__":
    unittest.main()
