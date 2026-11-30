daftar_tugas = []

while True:
    print("\n=== APLIKASI CATATAN TUGAS ===")
    print("1. Lihat Semua Tugas")
    print("2. Tambah Tugas")
    print("3. Hapus Tugas")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    if pilihan == "1":
        print("\n--- DAFTAR TUGAS ---")
        if len(daftar_tugas) == 0:
            print("Belum ada tugas.")
        else:
            for i, tugas in enumerate(daftar_tugas, start=1):
                print(f"{i}. {tugas}")

    elif pilihan == "2":
        tugas_baru = input("Tulis tugas baru: ")
        daftar_tugas.append(tugas_baru)
        print("Tugas berhasil ditambahkan!")

    elif pilihan == "3":
        if len(daftar_tugas) == 0:
            print("Daftar masih kosong.")
        else:
            try:
                nomor = int(input("Nomor tugas yang dihapus: "))
                terhapus = daftar_tugas.pop(nomor - 1)
                print(f"Tugas '{terhapus}' telah dihapus.")
            except (ValueError, IndexError):
                print("Nomor tidak valid! Masukkan angka sesuai daftar.")

    elif pilihan == "4":
        print("Sampai jumpa!")
        break
    else:
        print("Pilihan tidak ada, ketik 1, 2, 3, atau 4.")
