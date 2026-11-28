# Implementasi Automation Testing dan Environment Staging

Proyek Latihan Terstruktur Minggu 13 - Implementasi Automation Testing dan Environment Staging menggunakan Selenium, PyTest, dan GitHub Actions.

**Mata Kuliah:** Implementasi dan Pengujian Perangkat Lunak (25KD1502)
**Latihan Terstruktur:** Minggu 13

---

## 1. Deskripsi Proyek

Proyek ini merupakan implementasi automation testing untuk aplikasi web sederhana "Aplikasi Kontak" yang dibangun menggunakan Flask. Pengujian dilakukan secara otomatis menggunakan Selenium WebDriver dengan PyTest sebagai testing framework. Proyek ini juga dilengkapi dengan konfigurasi GitHub Actions untuk Continuous Integration (CI) yang menjalankan pengujian secara otomatis setiap kali ada push atau pull request.

Aplikasi yang diuji menyediakan fitur pengiriman pesan kontak dengan validasi input (nama, email, subjek, dan pesan). Beberapa skenario pengujian mencakup: pembukaan halaman, navigasi, pengisian dan pengiriman form, validasi input, dan verifikasi hasil.

## 2. Tujuan Proyek

1. Menerapkan environment automation testing yang dapat direproduksi.
2. Menggunakan virtual environment Python (venv) untuk isolasi dependensi.
3. Menerapkan Selenium WebDriver untuk browser automation (UI testing).
4. Menerapkan PyTest sebagai testing framework.
5. Mengelola environment variables menggunakan python-dotenv.
6. Mengelola file `.env` dan `.gitignore` dengan benar (tidak commit kredensial).
7. Membuat deployment script automation ke staging.
8. Mengintegrasikan GitHub Actions untuk Continuous Integration.
9. Membuat health check dan verifikasi environment.
10. Membuat dokumentasi setup menggunakan README.md.

## 3. Teknologi yang Digunakan

| Teknologi | Versi | Keterangan |
|-----------|-------|------------|
| Python | 3.12 | Bahasa pemrograman |
| Flask | 3.0.0 | Web framework (aplikasi under test) |
| PyTest | 8.3.2 | Testing framework |
| Selenium | 4.23.0 | Browser automation (UI testing) |
| webdriver-manager | 4.0.2 | Pengelolaan ChromeDriver otomatis |
| python-dotenv | 1.0.1 | Manajemen environment variables |
| requests | 2.32.3 | HTTP client untuk health check |
| pytest-html | 4.1.1 | Laporan pengujian HTML |
| Google Chrome | stable | Browser untuk Selenium |
| GitHub Actions | - | CI/CD pipeline |

## 4. Struktur Folder

```
implementasi-automation-testing-staging/
+-- app.py                      # Aplikasi Flask (sistem under test)
+-- health_check.py             # Script health check sebelum testing
+-- run_tests.py                # Script runner otomatis (start Flask + health check + PyTest)
+-- requirements.txt            # Dependensi Python
+-- .env.example                # Contoh variabel environment
+-- .gitignore                  # File yang diabaikan Git
+-- pytest.ini                  # Konfigurasi PyTest
+-- README.md                   # Dokumentasi ini
+-- tests/
|   +-- __init__.py
|   +-- conftest.py             # Konfigurasi pytest & fixtures
|   +-- test_app.py             # Test case automation (12 skenario)
|   +-- pages/
|       +-- __init__.py
|       +-- base_page.py        # Page Object Model base class
+-- .github/
    +-- workflows/
        +-- test.yml            # GitHub Actions workflow
```

## 5. Prasyarat Instalasi

Sebelum memulai, pastikan telah menginstal:

1. **Python 3.10 atau lebih baru** - https://www.python.org/downloads/
2. **Google Chrome** - Browser untuk Selenium https://www.google.com/chrome/
3. **Git** - Untuk version control https://git-scm.com/downloads

## 6. Langkah Setup Virtual Environment

Buka terminal di folder proyek, lalu jalankan:

```bash
# Masuk ke folder proyek
cd implementasi-automation-testing-staging

# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Windows (CMD):
venv\Scripts\activate.bat

# Linux / macOS:
source venv/bin/activate
```

> **Catatan PowerShell:** Jika muncul error "running scripts is disabled", jalankan:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

## 7. Instalasi Dependensi

Setelah virtual environment diaktifkan, instal semua dependensi:

```bash
pip install -r requirements.txt
```

## 8. Konfigurasi File .env

1. Salin file `.env.example` menjadi `.env`:

```bash
# Windows (CMD)
copy .env.example .env

# Windows (PowerShell)
Copy-Item .env.example .env

# Linux / macOS
cp .env.example .env
```

2. Edit file `.env` dan sesuaikan nilai sesuai kebutuhan:

```env
BASE_URL=http://127.0.0.1:5000
TEST_USER=testuser
TEST_PASS=testpass123
BROWSER=chrome
HEADLESS=true
```

> **Penting:** File `.env` **tidak boleh** di-commit ke repository (sudah diatur di `.gitignore`).

## 9. Cara Menjalankan Aplikasi

Jalankan aplikasi Flask:

```bash
python app.py
```

Aplikasi akan berjalan di `http://127.0.0.1:5000`.

Verifikasi dengan membuka browser dan mengakses `http://127.0.0.1:5000`.

## 10. Cara Menjalankan Automation Testing

### Cara 1: Menggunakan Runner Script (Direkomendasikan)

Runner script akan otomatis menjalankan Flask, health check, dan PyTest:

```bash
python run_tests.py
```

Keuntungan:
- Tidak perlu menjalankan Flask secara manual.
- Aplikasi tidak akan dijalankan dua kali.
- Proses Flask dihentikan otomatis setelah pengujian.
- Health check dijalankan otomatis sebelum PyTest.

### Cara 2: Manual (2 Terminal)

#### Terminal 1: Jalankan Flask

```bash
python app.py
```

#### Terminal 2: Jalankan Health Check

```bash
python health_check.py
```

#### Terminal 2: Jalankan PyTest

```bash
pytest
```

Atau dengan opsi verbose:

```bash
pytest tests/ -v
```

### Cara 3: Dengan Laporan HTML

```bash
pytest tests/ -v --html=report.html --self-contained-html
```

Laporan akan tersimpan dalam file `report.html`.

## 11. Cara Menjalankan Health Check

```bash
python health_check.py
```

Health check akan memeriksa apakah aplikasi dapat diakses melalui endpoint `/health`.

> **Catatan:** Pastikan aplikasi Flask sudah berjalan sebelum menjalankan health check.
> Atau gunakan `python run_tests.py` yang akan menjalankan semuanya otomatis.

## 12. Konfigurasi GitHub Actions

Workflow GitHub Actions terletak di `.github/workflows/test.yml`.

### Konfigurasi GitHub Secrets

Untuk menjalankan GitHub Actions, konfigurasikan secrets berikut di repository GitHub:

1. Buka repository di GitHub -> **Settings** -> **Secrets and variables** -> **Actions**
2. Klik **New repository secret**
3. Tambahkan secret berikut:

| Nama Secret | Nilai Contoh | Keterangan |
|-------------|--------------|------------|
| `BASE_URL` | `http://127.0.0.1:5000` | URL aplikasi staging |
| `TEST_USER` | `testuser` | Username untuk testing |

### Trigger Workflow

Workflow di-trigger oleh:
- **push** ke branch `main` atau `master`
- **pull_request** ke branch `main` atau `master`

### Cara Kerja Workflow

Workflow melakukan hal berikut secara otomatis:
1. Checkout repository
2. Setup Python 3.12
3. Install Google Chrome
4. Install Python dependencies
5. Setup environment variables dari GitHub Secrets
6. Start Flask application (simulasi staging di CI runner)
7. Health check - memastikan aplikasi dapat diakses sebelum testing
8. Jalankan PyTest dalam mode headless
9. Upload test report sebagai artifact

## 13. Penjelasan Environment Staging

**Penting:** Proyek ini **tidak memiliki staging server publik** yang sesungguhnya.

Sebagai alternatif realistis untuk keperluan pembelajaran, GitHub Actions workflow **mensimulasikan staging** dengan cara:
- Menjalankan aplikasi Flask langsung di CI runner (Ubuntu)
- Melakukan health check sebelum testing
- Menjalankan automation test dalam mode headless

**Keterbatasan:**
- Tidak ada server staging yang terpisah atau publik
- Aplikasi berjalan di runner CI, bukan di environment terpisah
- Tidak ada URL staging yang dapat diakses dari luar
- Simulasi ini cukup untuk demonstrasi automation testing, tetapi tidak mencerminkan deployment production yang sesungguhnya

## 14. Troubleshooting

| Masalah | Penyebab Kemungkinan | Solusi |
|---------|---------------------|--------|
| `ModuleNotFoundError: No module named 'flask'` | Dependency belum terinstal | Jalankan `pip install -r requirements.txt` |
| `SessionNotCreatedException` | Versi Chrome dan ChromeDriver tidak cocok | `webdriver-manager` akan mengelola ini otomatis |
| `WebDriverException` | Google Chrome belum terinstal | Install Google Chrome browser |
| `Connection refused` | Aplikasi Flask belum berjalan | Jalankan `python app.py` terlebih dahulu |
| Health check gagal | BASE_URL salah atau aplikasi tidak aktif | Periksa file `.env` dan pastikan Flask berjalan |
| Test gagal di GitHub Actions | Headless mode masalah | Pastikan `HEADLESS=true` dan Chrome diinstall dengan benar |
| `pytest: command not found` | Virtual environment belum diaktifkan | Aktifkan venv terlebih dahulu |
| PowerShell execution policy error | Script execution disabled | Jalankan `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |

## 15. Hasil Pengujian

### Hasil Pengujian Lokal

Semua 12 skenario pengujian berhasil dijalankan dan lulus:

| No | Test Case | Status |
|----|-----------|--------|
| 1 | `test_homepage_loads` | PASS |
| 2 | `test_homepage_has_navigation` | PASS |
| 3 | `test_homepage_navigation_works` | PASS |
| 4 | `test_about_page_loads` | PASS |
| 5 | `test_about_page_has_navigation` | PASS |
| 6 | `test_contact_page_loads` | PASS |
| 7 | `test_contact_form_success` | PASS |
| 8 | `test_contact_form_missing_name` | PASS |
| 9 | `test_contact_form_invalid_email` | PASS |
| 10 | `test_contact_form_short_message` | PASS |
| 11 | `test_success_page_shows_data` | PASS |
| 12 | `test_health_endpoint_returns_healthy` | PASS |

### Status Health Check

Health check berhasil - aplikasi dapat diakses melalui endpoint `/health` dan mengembalikan status `healthy`.

### Status GitHub Actions

Status: **BERHASIL** (Pipeline terakhir: run #46128731738, conclusion: success).

Semua 7 step lulus:
1. Set up job - Success
2. Checkout repository - Success
3. Setup Python - Success
4. Install Chrome browser - Success
5. Install dependencies - Success
6. Setup environment file - Success
7. Start app, health check, and run tests - Success
8. Upload test report - Success

Link: https://github.com/nazlaej/implementasi-automation-testing-staging/actions

### Status Repository GitHub

Repository: https://github.com/nazlaej/implementasi-automation-testing-staging
Branch: main
Status: **Sudah di-push** ke GitHub.

Commits:
1. `77188ea` - feat: implement automation testing dengan Selenium, PyTest, dan GitHub Actions
2. `c204d37` - fix: update Chrome installation in GitHub Actions
3. `3f3a9af` - fix: update Chrome installation in GitHub Actions (background process fix)
4. `ab736b9` - feat: add run_tests.py runner and improve health_check.py

---

## Catatan Penting

- File `.env` **tidak boleh** di-commit ke repository (sudah diatur di `.gitignore`).
- Jangan memasukkan password, token, API key, atau kredensial pribadi ke repository.
- Gunakan GitHub Secrets untuk menyimpan informasi sensitif di CI/CD.
- Aplikasi Flask ini adalah demo untuk keperluan pembelajaran automation testing.