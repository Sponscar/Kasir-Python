def hitung_total(harga_list):
    return sum(harga_list)

def hitung_diskon(total):
    # Diskon 10% jika total > 100000
    if total > 100000:
        return total * 0.1
    return 0

def hitung_pajak(total):
    # Pajak 10%
    return total * 0.1

def hitung_total_akhir(total):
    diskon = hitung_diskon(total)
    pajak = hitung_pajak(total)
    return total - diskon + pajak

def proses_pembayaran(total_akhir, uang):
    if uang < total_akhir:
        return "Uang tidak cukup"
    kembalian = uang - total_akhir
    return kembalian