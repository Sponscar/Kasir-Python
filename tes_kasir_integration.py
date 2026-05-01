import unittest
from kasir import hitung_total, hitung_total_akhir, proses_pembayaran

class TestKasirIntegration(unittest.TestCase):

    def test_alur_transaksi(self):
        harga = [50000, 60000]  # total = 110000
        total = hitung_total(harga)
        total_akhir = hitung_total_akhir(total)

        # Perhitungan:
        # diskon = 11000
        # pajak = 11000 (karena dihitung dari total, bukan setelah diskon)
        # total akhir = 110000 - 11000 + 11000 = 110000

        self.assertEqual(total_akhir, 110000)

    def test_pembayaran_cukup(self):
        hasil = proses_pembayaran(50000, 60000)
        self.assertEqual(hasil, 10000)

    def test_pembayaran_kurang(self):
        hasil = proses_pembayaran(70000, 50000)
        self.assertEqual(hasil, "Uang tidak cukup")
        
    # Tes Case transaksi besar dan pembayaran lebih
    def test_transaksi_besar(self):
        harga = [100000, 200000]  # total = 300000
        total = hitung_total(harga)
        total_akhir = hitung_total_akhir(total)

        # diskon = 30000, pajak = 30000 → tetap 300000
        self.assertEqual(total_akhir, 300000)

        hasil = proses_pembayaran(total_akhir, 350000)
        self.assertEqual(hasil, 50000)
        
    # Tes Case Pembayaran dengan nilai desimal
    def test_pembayaran_desimal(self):
        total = 55555
        total_akhir = hitung_total_akhir(total)
        kembalian = proses_pembayaran(total_akhir, total_akhir + 0.5)
        self.assertAlmostEqual(kembalian, 0.5)

if __name__ == "__main__":
    unittest.main(argv=[''], exit=False)