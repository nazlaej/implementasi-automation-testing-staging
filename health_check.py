"""
Health Check Script

Memastikan aplikasi staging dapat diakses sebelum automation testing dijalankan.
Digunakan baik secara lokal maupun dalam GitHub Actions workflow.

Penggunaan:
    python health_check.py

Pastikan aplikasi Flask sudah berjalan sebelum menjalankan script ini,
atau gunakan run_tests.py yang akan menjalankan Flask secara otomatis.
"""

import os
import sys
import time
import requests
from dotenv import load_dotenv

# Muat environment variables
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000")
# Pastikan BASE_URL tidak kosong dan tidak memiliki trailing slash
BASE_URL = BASE_URL.strip().rstrip("/")
if not BASE_URL:
    BASE_URL = "http://127.0.0.1:5000"

HEALTH_ENDPOINT = f"{BASE_URL}/health"
MAX_RETRIES = int(os.getenv("HEALTH_CHECK_MAX_RETRIES", "30"))
RETRY_INTERVAL = int(os.getenv("HEALTH_CHECK_RETRY_INTERVAL", "2"))


def check_health(url: str, timeout: int = 10) -> bool:
    """
    Melakukan health check ke endpoint /health.

    Returns True jika aplikasi sehat, False jika tidak.
    """
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "healthy":
                return True
        return False
    except requests.exceptions.ConnectionError:
        # Aplikasi belum berjalan atau tidak dapat diakses
        return False
    except requests.exceptions.Timeout:
        # Timeout - aplikasi mungkin lambat merespons
        return False
    except requests.exceptions.RequestException:
        return False
    except (ValueError, KeyError):
        # Response bukan JSON atau tidak memiliki field 'status'
        return False


def wait_for_app(max_retries: int = MAX_RETRIES, interval: int = RETRY_INTERVAL) -> bool:
    """
    Menunggu aplikasi siap dengan melakukan health check berulang.

    Returns True jika aplikasi siap, False jika gagal setelah semua retry.
    """
    print(f"Memeriksa ketersediaan aplikasi di {HEALTH_ENDPOINT}...")
    print(f"Maksimal {max_retries} percobaan dengan interval {interval} detik.")

    for attempt in range(1, max_retries + 1):
        if check_health(HEALTH_ENDPOINT):
            print(f"[OK] Aplikasi siap di percobaan ke-{attempt}.")
            return True
        if attempt == 1:
            print(f"[Attempt {attempt}/{max_retries}] Aplikasi belum siap...")
            print(f"       Pastikan Flask sudah berjalan: python app.py")
        else:
            print(f"[Attempt {attempt}/{max_retries}] Aplikasi belum siap, mencoba lagi dalam {interval} detik...")
        time.sleep(interval)

    print(f"[FAIL] Aplikasi tidak siap setelah {max_retries} percobaan.")
    return False


def main():
    """Fungsi utama health check."""
    print("=" * 60)
    print("HEALTH CHECK - Implementasi Automation Testing Staging")
    print("=" * 60)
    print(f"BASE_URL: {BASE_URL}")
    print(f"Health Endpoint: {HEALTH_ENDPOINT}")
    print("-" * 60)

    # Cek apakah .env file ada
    if not os.path.exists(".env"):
        print("[WARNING] File .env tidak ditemukan. Menggunakan nilai default.")
        print("          Salin .env.example menjadi .env dan sesuaikan nilainya.")

    success = wait_for_app()

    if success:
        print("-" * 60)
        print("[HASIL] Health check BERHASIL - Aplikasi siap untuk testing.")
        print("=" * 60)
        sys.exit(0)
    else:
        print("-" * 60)
        print("[HASIL] Health check GAGAL - Aplikasi tidak dapat diakses.")
        print("        Pastikan aplikasi Flask berjalan: python app.py")
        print("=" * 60)
        sys.exit(1)


if __name__ == "__main__":
    main()
