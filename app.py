"""
Aplikasi Web Contoh - Form Kontak Sederhana

Aplikasi ini dibuat sebagai objek pengujian untuk implementasi
Automation Testing menggunakan Selenium dan PyTest.

Route yang tersedia:
- GET  /          : Halaman beranda
- GET  /about     : Halaman tentang aplikasi
- GET  /contact   : Halaman form kontak
- POST /contact   : Proses pengiriman form kontak
- GET  /success   : Halaman konfirmasi pengiriman berhasil
- GET  /health    : Health check endpoint
"""

import os
import re
from flask import Flask, render_template_string, request, redirect, url_for
from dotenv import load_dotenv

# Muat variabel environment dari file .env (jika ada)
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")

# Penyimpanan pesan kontak dalam memori (untuk demo)
messages = []
message_counter = 1


@app.route("/")
def home():
    """Halaman beranda."""
    return render_template_string("""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Beranda - Aplikasi Kontak</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2E74B5; text-align: center; }
        nav { text-align: center; margin: 20px 0; }
        nav a { margin: 0 10px; padding: 10px 20px; background: #2E74B5; color: white; text-decoration: none; border-radius: 4px; }
        nav a:hover { background: #1F5C8E; }
        .feature { margin: 20px 0; padding: 15px; background: #EAF1FB; border-left: 4px solid #2E74B5; border-radius: 4px; }
        .btn { display: inline-block; padding: 12px 24px; background: #538135; color: white; text-decoration: none; border-radius: 4px; margin-top: 10px; }
        .btn:hover { background: #3E6B28; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Selamat Datang di Aplikasi Kontak</h1>
        <nav>
            <a href="{{ url_for('home') }}">Beranda</a>
            <a href="{{ url_for('about') }}">Tentang</a>
            <a href="{{ url_for('contact') }}">Kontak</a>
        </nav>
        <div class="feature">
            <h3>Aplikasi Web Sederhana</h3>
            <p>Aplikasi ini digunakan sebagai objek pengujian automation testing dengan Selenium dan PyTest.</p>
            <p>Fitur yang tersedia: pengiriman pesan kontak dengan validasi input.</p>
        </div>
        <a href="{{ url_for('contact') }}" class="btn">Kirim Pesan</a>
    </div>
</body>
</html>
    """)


@app.route("/about")
def about():
    """Halaman tentang aplikasi."""
    return render_template_string("""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tentang - Aplikasi Kontak</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2E74B5; text-align: center; }
        nav { text-align: center; margin: 20px 0; }
        nav a { margin: 0 10px; padding: 10px 20px; background: #2E74B5; color: white; text-decoration: none; border-radius: 4px; }
        nav a:hover { background: #1F5C8E; }
        .content { line-height: 1.6; color: #333; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Tentang Aplikasi</h1>
        <nav>
            <a href="{{ url_for('home') }}">Beranda</a>
            <a href="{{ url_for('about') }}">Tentang</a>
            <a href="{{ url_for('contact') }}">Kontak</a>
        </nav>
        <div class="content">
            <p>Aplikasi ini adalah aplikasi web sederhana yang dibuat untuk demonstrasi
            implementasi Automation Testing menggunakan Selenium WebDriver dan PyTest.</p>
            <p><strong>Teknologi yang digunakan:</strong></p>
            <ul>
                <li>Python 3.x</li>
                <li>Flask (Web Framework)</li>
                <li>Selenium WebDriver (Browser Automation)</li>
                <li>PyTest (Testing Framework)</li>
                <li>python-dotenv (Environment Variables)</li>
            </ul>
            <p>Aplikasi ini memiliki form kontak dengan validasi input yang dapat diuji
            secara otomatis melalui browser.</p>
        </div>
    </div>
</body>
</html>
    """)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    """Halaman form kontak dan pemrosesan pengiriman pesan."""
    if request.method == "POST":
        nama = request.form.get("nama", "").strip()
        email = request.form.get("email", "").strip()
        subjek = request.form.get("subjek", "").strip()
        pesan = request.form.get("pesan", "").strip()

        # Validasi input
        errors = []
        if not nama:
            errors.append("Nama wajib diisi.")
        if not email:
            errors.append("Email wajib diisi.")
        elif not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
            errors.append("Format email tidak valid.")
        if not subjek:
            errors.append("Subjek wajib diisi.")
        if not pesan:
            errors.append("Pesan wajib diisi.")
        elif len(pesan) < 10:
            errors.append("Pesan minimal 10 karakter.")

        if errors:
            return render_template_string("""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kontak - Aplikasi Kontak</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2E74B5; text-align: center; }
        nav { text-align: center; margin: 20px 0; }
        nav a { margin: 0 10px; padding: 10px 20px; background: #2E74B5; color: white; text-decoration: none; border-radius: 4px; }
        nav a:hover { background: #1F5C8E; }
        .error { background: #FFF4E5; border-left: 4px solid #C55A11; padding: 12px; margin: 15px 0; border-radius: 4px; color: #C55A11; }
        .error ul { margin: 0; padding-left: 20px; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #333; }
        input, textarea { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; font-family: Arial, sans-serif; }
        button { padding: 12px 24px; background: #2E74B5; color: white; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; width: 100%; }
        button:hover { background: #1F5C8E; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Form Kontak</h1>
        <nav>
            <a href="{{ url_for('home') }}">Beranda</a>
            <a href="{{ url_for('about') }}">Tentang</a>
            <a href="{{ url_for('contact') }}">Kontak</a>
        </nav>
        <div class="error"><strong>Terjadi kesalahan:</strong><ul>{% for e in errors %}<li>{{ e }}</li>{% endfor %}</ul></div>
        <form method="POST" action="{{ url_for('contact') }}">
            <div class="form-group">
                <label for="nama">Nama Lengkap</label>
                <input type="text" id="nama" name="nama" value="{{ nama }}" placeholder="Masukkan nama Anda">
            </div>
            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" value="{{ email }}" placeholder="contoh@email.com">
            </div>
            <div class="form-group">
                <label for="subjek">Subjek</label>
                <input type="text" id="subjek" name="subjek" value="{{ subjek }}" placeholder="Subjek pesan">
            </div>
            <div class="form-group">
                <label for="pesan">Pesan</label>
                <textarea id="pesan" name="pesan" rows="5" placeholder="Tulis pesan Anda (minimal 10 karakter)">{{ pesan }}</textarea>
            </div>
            <button type="submit">Kirim Pesan</button>
        </form>
    </div>
</body>
</html>
            """, errors=errors, nama=nama, email=email, subjek=subjek, pesan=pesan), 422

        # Simpan pesan
        global message_counter
        msg_id = message_counter
        message_counter += 1

        messages.append({
            "id": msg_id,
            "nama": nama,
            "email": email,
            "subjek": subjek,
            "pesan": pesan,
        })

        return redirect(url_for("success", msg_id=msg_id))

    # GET - tampilkan form kontak
    return render_template_string("""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kontak - Aplikasi Kontak</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2E74B5; text-align: center; }
        nav { text-align: center; margin: 20px 0; }
        nav a { margin: 0 10px; padding: 10px 20px; background: #2E74B5; color: white; text-decoration: none; border-radius: 4px; }
        nav a:hover { background: #1F5C8E; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #333; }
        input, textarea { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; font-family: Arial, sans-serif; }
        button { padding: 12px 24px; background: #2E74B5; color: white; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; width: 100%; }
        button:hover { background: #1F5C8E; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Form Kontak</h1>
        <nav>
            <a href="{{ url_for('home') }}">Beranda</a>
            <a href="{{ url_for('about') }}">Tentang</a>
            <a href="{{ url_for('contact') }}">Kontak</a>
        </nav>
        <form method="POST" action="{{ url_for('contact') }}">
            <div class="form-group">
                <label for="nama">Nama Lengkap</label>
                <input type="text" id="nama" name="nama" placeholder="Masukkan nama Anda">
            </div>
            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" placeholder="contoh@email.com">
            </div>
            <div class="form-group">
                <label for="subjek">Subjek</label>
                <input type="text" id="subjek" name="subjek" placeholder="Subjek pesan">
            </div>
            <div class="form-group">
                <label for="pesan">Pesan</label>
                <textarea id="pesan" name="pesan" rows="5" placeholder="Tulis pesan Anda (minimal 10 karakter)"></textarea>
            </div>
            <button type="submit">Kirim Pesan</button>
        </form>
    </div>
</body>
</html>
    """)


@app.route("/success/<int:msg_id>")
def success(msg_id):
    """Halaman konfirmasi pengiriman berhasil."""
    msg = None
    for m in messages:
        if m["id"] == msg_id:
            msg = m
            break

    if not msg:
        return redirect(url_for("home"))

    return render_template_string("""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pesan Terkirim - Aplikasi Kontak</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #538135; text-align: center; }
        nav { text-align: center; margin: 20px 0; }
        nav a { margin: 0 10px; padding: 10px 20px; background: #2E74B5; color: white; text-decoration: none; border-radius: 4px; }
        nav a:hover { background: #1F5C8E; }
        .detail { margin: 20px 0; padding: 15px; background: #E7F4E4; border-left: 4px solid #538135; border-radius: 4px; }
        .detail p { margin: 5px 0; }
        .btn { display: inline-block; padding: 10px 20px; background: #2E74B5; color: white; text-decoration: none; border-radius: 4px; margin: 5px; }
        .btn:hover { background: #1F5C8E; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Pesan Berhasil Terkirim!</h1>
        <nav>
            <a href="{{ url_for('home') }}">Beranda</a>
            <a href="{{ url_for('about') }}">Tentang</a>
            <a href="{{ url_for('contact') }}">Kontak</a>
        </nav>
        <div class="detail">
            <p><strong>Nomor Pesan:</strong> #{{ msg.id }}</p>
            <p><strong>Nama:</strong> {{ msg.nama }}</p>
            <p><strong>Email:</strong> {{ msg.email }}</p>
            <p><strong>Subjek:</strong> {{ msg.subjek }}</p>
            <p><strong>Pesan:</strong> {{ msg.pesan }}</p>
        </div>
        <a href="{{ url_for('contact') }}" class="btn">Kirim Pesan Lagi</a>
        <a href="{{ url_for('home') }}" class="btn">Kembali ke Beranda</a>
    </div>
</body>
</html>
    """, msg=msg)


@app.route("/health")
def health():
    """Health check endpoint untuk memastikan aplikasi berjalan."""
    return {
        "status": "healthy",
        "service": "aplikasi-kontak",
        "version": "1.0.0",
    }, 200


if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    app.run(host=host, port=port, debug=debug)
