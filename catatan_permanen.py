NAMA_FILE = "data_tugas.txt"

while True:
    print("\n=== CATATAN TUGAS PERMANEN ===")
    print("1. Lihat Tugas (dari File)")
    print("2. Tambah Tugas (Simpan ke File)")
    print("3. Keluar")

    pilih = input("Pilih (1-3): ")

    if pilih == "1":
        print("\n--- ISI FILE DATA_TUGAS.TXT ---")
        try:
            with open(NAMA_FILE, "r") as file:
                isi = file.read()
                print(isi if isi else "File masih kosong.")
        except FileNotFoundError:
            print("Belum ada file catatan. Tambah tugas dulu!")

    elif pilih == "2":
        tugas = input("Tulis tugas baru: ")
        # Mode "a" (append) menambahkan teks baru tanpa menghapus isi lama
        with open(NAMA_FILE, "a") as file:
            file.write(f"- {tugas}\n")
        print("Tersimpan permanen ke data_tugas.txt!")

    elif pilih == "3":
        break
