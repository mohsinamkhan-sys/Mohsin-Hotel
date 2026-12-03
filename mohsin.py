import http.server
import socketserver
import webbrowser

HTML = """
<html>
<head><title>Mohsin Hotel</title></head>
<body style="font-family:Arial; text-align:center; background:#fff8e1; margin:0;">
<div style="background:#c62828; color:white; padding:30px;">
<h1>MOHSIN HOTEL</h1>
<p>Zaiqa jo yaad rahe!</p>
</div>
<h2 style="margin-top:30px;">Hamara Menu</h2>
<div style="font-size:20px; line-height:2;">
🍔 Zinger Burger - Rs. 450 <br>
🍕 Chicken Pizza - Rs. 950 <br>
🍗 Chicken Karahi - Rs. 1200 <br>
🥤 Cold Drink - Rs. 150
</div>
<br><br>
<button style="background:#c62828; color:white; padding:15px 30px; font-size:18px; border:none; border-radius:10px;">Order Karo</button>
<p style="margin-top:30px;">Riyadh, Saudi Arabia | Call: 0555-0100</p>
</body>
</html>
"""

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(HTML.encode())

with socketserver.TCPServer(("", 8000), Handler) as httpd:
    print("Website chal rahi hai...")
    webbrowser.open("http://localhost:8000")
    httpd.serve_forever()