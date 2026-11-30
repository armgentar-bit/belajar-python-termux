import os
import shutil
from datetime import datetime

# Siapkan folder simulasi berisi file acak
target_folder = "folder_berantakan"
os.makedirs(target_folder, exist_ok=True)

contoh_file = ["catatan.txt", "laporan.pdf", "foto.jpg", "skrip.py", "data.json", "musik.mp3"]
for nama in contoh_file:
    open(os.path.join(target_folder, nama), "w").close()

print(f"Isi awal '{target_folder}':", os.listdir(target_folder))

# Aturan pengelompokan otomatis berdasarkan ekstensi
kategori = {
    "Dokumen": [".txt", ".pdf", ".docx"],
    "Gambar": [".jpg", ".png", ".jpeg"],
    "Kode_dan_Data": [".py", ".json", ".html"],
    "Media": [".mp3", ".mp4"]
}

log_aksi = []

for file in os.listdir(target_folder):
    jalur_file = os.path.join(target_folder, file)
    if os.path.isfile(jalur_file):
        _, ekstensi = os.path.splitext(file)
        tujuan = "Lainnya"
        for nama_kat, daftar_eks in kategori.items():
            if ekstensi.lower() in daftar_eks:
                tujuan = nama_kat
                break
        
        folder_tujuan = os.path.join(target_folder, tujuan)
        os.makedirs(folder_tujuan, exist_ok=True)
        shutil.move(jalur_file, os.path.join(folder_tujuan, file))
        log_aksi.append(f"[{datetime.now().strftime('%H:%M:%S')}] Pindah {file} -> {tujuan}/")

print("\n--- Laporan Automasi ---")
for baris in log_aksi:
    print(baris)

print(f"\nStruktur akhir '{target_folder}':", os.listdir(target_folder))
