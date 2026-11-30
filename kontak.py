# Dictionary untuk menyimpan data berpasangan (Nama: Nomor HP)
buku_kontak = {}

# Fungsi 1: Menampilkan kontak
def tampilkan_kontak():
    print("\n--- DAFTAR KONTAK ---")
    if not buku_kontak:
        print("Buku kontak masih kosong.")
    else:
        for nama, nomor in buku_kontak.items():
            print(f"Nama: {nama} | HP: {nomor}")

# Fungsi 2: Menambah kontak
def tambah_kontak():
    nama = input("Masukkan nama: ")
    nomor = input("Masukkan nomor HP: ")
    buku_kontak[nama] = nomor
    print(f"Kontak {nama} berhasil disimpan!")

# Program Utama
while True:
    print("\n=== BUKU KONTAK PYTHON ===")
    print("1. Lihat Kontak")
    print("2. Tambah Kontak")
    print("3. Keluar")

    pilih = input("Pilih menu (1-3): ")
    if pilih == "1":
        tampilkan_kontak()
    elif pilih == "2":
        tambah_kontak()
    elif pilih == "3":
        break
