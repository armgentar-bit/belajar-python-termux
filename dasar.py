print("=== PROGRAM CEK NILAI ===")
nama = input("Masukkan nama siswa: ")

# int() mengubah teks input menjadi angka bulat agar bisa dihitung
tugas = int(input("Nilai Tugas (0-100): "))
ujian = int(input("Nilai Ujian (0-100): "))

rata_rata = (tugas + ujian) / 2
print(f"\nHalo {nama}, nilai rata-ratamu adalah {rata_rata}")

if rata_rata >= 75:
    print("Status: LULUS!")
else:
    print("Status: TIDAK LULUS, tetap semangat belajar!")
