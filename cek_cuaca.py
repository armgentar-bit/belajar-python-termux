import urllib.request
import json

host = "https://api.open-meteo.com/v1/forecast"
param = "?latitude=-6.595&longitude=106.816&current=temperature_2m,wind_speed_10m"
url = host + param

print("Mengambil data cuaca dari internet...")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
respon = urllib.request.urlopen(req)
data = json.loads(respon.read().decode("utf-8"))

cuaca = data["current"]
print("\n=== CUACA BOGOR SAAT INI ===")
print(f"Suhu Udara      : {cuaca['temperature_2m']}°C")
print(f"Kecepatan Angin : {cuaca['wind_speed_10m']} km/jam")

