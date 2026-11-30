import random

angka_rahasia = random.randint(1, 10)
tebakan = 0
percobaan = 0

print("=== GAME TEBAK ANGKA (1 - 10) ===")

while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan tebakanmu: "))
    percobaan = percobaan + 1

    if tebakan < angka_rahasia:
        print("Terlalu kecil! Coba lagi.")
    elif tebakan > angka_rahasia:
        print("Terlalu besar! Coba lagi.")
    else:
        print(f"BENAR! Angkanya {angka_rahasia}. Kamu menebak dalam {percobaan} kali.")
