# 1. Membuat Cetakan (Class)
class RekeningBank:
    def __init__(self, pemilik, saldo_awal):
        self.pemilik = pemilik
        self.saldo = saldo_awal

    def cek_saldo(self):
        print(f"[{self.pemilik}] Saldo saat ini: Rp{self.saldo:,}")

    def setor(self, jumlah):
        self.saldo += jumlah
        print(f"[{self.pemilik}] Setor Rp{jumlah:,} berhasil.")

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            print(f"[{self.pemilik}] Gagal! Saldo tidak cukup.")
        else:
            self.saldo -= jumlah
            print(f"[{self.pemilik}] Tarik Rp{jumlah:,} berhasil.")

# 2. Mencetak Objek dari Class di atas
akun1 = RekeningBank("Armand", 500000)
akun2 = RekeningBank("Budi", 100000)

# 3. Menggunakan Method pada masing-masing Objek
print("=== TRANSAKSI BANK OOP ===")
akun1.cek_saldo()
akun1.setor(250000)
akun1.tarik(100000)
akun1.cek_saldo()

print("-" * 30)
akun2.cek_saldo()
akun2.tarik(200000)
