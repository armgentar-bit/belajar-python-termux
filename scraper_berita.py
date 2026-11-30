import urllib.request
import re
import json
import html

url = "http://toscrape.com"
print(f"Mengambil data dari {url}...")

req = urllib.request.urlopen(url)
konten = req.read().decode("utf-8")

# Ekstrak teks kutipan dan penulis menggunakan pola HTML
kutipan_list = re.findall(r'<span class="text" itemprop="text">(.*?)</span>', konten)
penulis_list = re.findall(r'<small class="author" itemprop="author">(.*?)</small>', konten)

hasil = []
for i in range(min(5, len(kutipan_list))):
    teks_bersih = html.unescape(kutipan_list[i])
    penulis_bersih = html.unescape(penulis_list[i])
    hasil.append({"nomor": i + 1, "kutipan": teks_bersih, "penulis": penulis_bersih})
    print(f"\n{i + 1}. {teks_bersih}\n   - {penulis_bersih}")

# Simpan hasil ke file JSON
with open("hasil_scrape.json", "w", encoding="utf-8") as f:
    json.dump(hasil, f, indent=2, ensure_ascii=False)

print("\nBerhasil disimpan ke hasil_scrape.json!")
