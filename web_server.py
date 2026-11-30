from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from datetime import datetime

class ServerMini(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            html = """
            <html>
            <head><title>Server Python Termux</title></head>
            <body style="font-family: sans-serif; padding: 20px;">
                <h2>Halo dari Web Server Python!</h2>
                <p>Server ini berjalan langsung di Termux Android.</p>
                <p>Cek data API JSON: <a href="/api/info">/api/info</a></p>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))
        elif self.path == "/api/info":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            data = {
                "status": "aktif",
                "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "perangkat": "Termux Python Server"
            }
            self.wfile.write(json.dumps(data).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"404 - Halaman tidak ditemukan")

PORT = 8080
server = HTTPServer(("0.0.0.0", PORT), ServerMini)
print(f"Server berjalan di http://localhost:{PORT}")
print("Tekan CTRL + C di Termux untuk menghentikan server.")
server.serve_forever()
