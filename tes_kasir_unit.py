import unittest
from kasir import hitung_total, hitung_diskon, hitung_pajak

class TestKasirUnit(unittest.TestCase):

    def test_hitung_total(self):
        self.assertEqual(hitung_total([10000, 20000]), 30000)

    def test_diskon_ada(self):
        self.assertEqual(hitung_diskon(150000), 15000)

    def test_diskon_tidak_ada(self):
        self.assertEqual(hitung_diskon(50000), 0)
        
    # Edge Case: total negatif
    def test_hitung_total_negatif(self):
        self.assertEqual(hitung_total([10000, -5000]), 5000)

    def test_pajak(self):
        self.assertEqual(hitung_pajak(100000), 10000)

    # Edge Case: list kosong
    def test_total_kosong(self):
        self.assertEqual(hitung_total([]), 0)


if __name__ == "__main__":
    unittest.main()