from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html><head><title>Mohsin Munir Hotel</title>
    <style>body{font-family:Arial;text-align:center;background:#fff8e1;padding:20px}
    h1{color:#b71c1c} .box{background:white;padding:20px;border-radius:15px;max-width:600px;margin:auto;box-shadow:0 0 10px #ccc}
    .item{display:flex;justify-content:space-between;padding:10px;border-bottom:1px solid #eee;font-size:18px}
    a{background:#25D366;color:white;padding:12px 25px;text-decoration:none;border-radius:25px;font-weight:bold}
    </style></head>
    <body><div class="box">
    <h1>Mohsin Munir Hotel</h1>
    <p>Katlang Ghundo • Pakistani Restaurant & Hotel</p>
    <h2>🍽️ Hamara Menu</h2>
    <div class="item"><span>🍗 Chicken Karahi</span><b>Rs 1200</b></div>
    <div class="item"><span>🍚 Chicken Biryani</span><b>Rs 350</b></div>
    <div class="item"><span>🥩 BBQ Tikka</span><b>Rs 600</b></div>
    <div class="item"><span>🍲 Daal Mash</span><b>Rs 300</b></div>
    <div class="item"><span>🍞 Roti / Naan</span><b>Rs 30</b></div>
    <br><br>
    <a href="https://wa.me/923000000000">WhatsApp pe Order Karo</a>
    <p><br>📍 Katlang, Ghundo<br>📞 0300-0000000</p>
    </div></body></html>
    '''

if __name__ == '__main__':
    app.run()