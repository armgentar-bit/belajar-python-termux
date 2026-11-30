import requests
from rich.console import Console
from rich.table import Table

console = Console()

with console.status("[bold green]Mengambil data cuaca Bogor..."):
    url = "https://api.open-meteo.com/v1/forecast"
    parameter = {
        "latitude": -6.595,
        "longitude": 106.816,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }
headers = {"User-Agent": "Mozilla/5.0"}
# Jauh lebih ringkas pakai requests!
data = requests.get(url, params=parameter, headers=headers).json()

cuaca = data["current"]

# Membuat tabel berwarna dengan pustaka rich
tabel = Table(title="Laporan Cuaca Real-Time Bogor")
tabel.add_column("Parameter", style="cyan", no_wrap=True)
tabel.add_column("Nilai", style="bold yellow")

tabel.add_row("Suhu Udara", f"{cuaca['temperature_2m']} °C")
tabel.add_row("Kelembapan", f"{cuaca['relative_humidity_2m']} %")
tabel.add_row("Kecepatan Angin", f"{cuaca['wind_speed_10m']} km/jam")

console.print(tabel)
