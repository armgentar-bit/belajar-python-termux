import sqlite3

# 1. Hubungkan atau buat file database otomatis
conn = sqlite3.connect("keuangan.db")
cursor = conn.cursor()

# 2. Buat tabel jika belum ada
cursor.execute("""
CREATE TABLE IF NOT EXISTS transaksi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keterangan TEXT NOT NULL,
    nominal INTEGER NOT NULL
)
""")
conn.commit()

def tambah_data(keterangan, nominal):
    cursor.execute("INSERT INTO transaksi (keterangan, nominal) VALUES (?, ?)", (keterangan, nominal))
    conn.commit()
    print(f"Tersimpan: {keterangan} (Rp{nominal:,})")

def tampilkan_data():
    cursor.execute("SELECT id, keterangan, nominal FROM transaksi")
    rows = cursor.fetchall()
    print("\n--- Daftar Catatan ---")
    total = 0
    for row in rows:
        print(f"{row[0]}. {row[1]} : Rp{row[2]:,}")
        total += row[2]
    print(f"Total: Rp{total:,}\n")

while True:
    print("1. Tambah Catatan | 2. Lihat Catatan | 3. Keluar")
    pilihan = input("Pilih menu (1/2/3): ")
    if pilihan == "1":
        ket = input("Keterangan: ")
        nom = int(input("Nominal (angka): "))
        tambah_data(ket, nom)
    elif pilihan == "2":
        tampilkan_data()
    elif pilihan == "3":
        break
    else:
        print("Pilihan tidak valid.")

conn.close()
