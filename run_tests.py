"""
Script Runner untuk Automation Testing

Script ini menjalankan seluruh alur pengujian secara otomatis:
1. Memeriksa apakah aplikasi Flask sudah berjalan.
2. Jika belum, menjalankan aplikasi Flask sebagai subprocess.
3. Menunggu aplikasi siap (health check).
4. Menjalankan seluruh test PyTest.
5. Menghentikan aplikasi Flask setelah pengujian selesai.

Penggunaan:
    python run_tests.py

Keuntungan:
- Tidak perlu menjalankan Flask secara manual.
- Aplikasi tidak akan dijalankan dua kali.
- Proses Flask akan dihentikan dengan benar setelah pengujian.
- Health check dijalankan otomatis sebelum PyTest.
"""

import os
import sys
import time
import subprocess
import signal
import requests
from dotenv import load_dotenv

# Muat environment variables
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").strip().rstrip("/")
if not BASE_URL:
    BASE_URL = "http://127.0.0.1:5000"

HEALTH_ENDPOINT = f"{BASE_URL}/health"
FLASK_PROCESS = None


def is_app_running() -> bool:
    """Cek apakah aplikasi Flask sudah berjalan."""
    try:
        response = requests.get(HEALTH_ENDPOINT, timeout=5)
        return response.status_code == 200 and response.json().get("status") == "healthy"
    except Exception:
        return False


def start_flask() -> subprocess.Popen:
    """Jalankan aplikasi Flask sebagai subprocess."""
    print("[INFO] Menjalankan aplikasi Flask...")
    process = subprocess.Popen(
        [sys.executable, "app.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    return process


def wait_for_flask(max_retries: int = 30, interval: int = 2) -> bool:
    """Tunggu hingga aplikasi Flask siap."""
    print(f"[INFO] Menunggu aplikasi siap di {HEALTH_ENDPOINT}...")
    for attempt in range(1, max_retries + 1):
        if is_app_running():
            print(f"[OK] Aplikasi siap di percobaan ke-{attempt}.")
            return True
        print(f"[Attempt {attempt}/{max_retries}] Aplikasi belum siap, menunggu {interval} detik...")
        time.sleep(interval)
    print(f"[FAIL] Aplikasi tidak siap setelah {max_retries} percobaan.")
    return False


def stop_flask(process: subprocess.Popen):
    """Hentikan proses Flask dengan benar."""
    if process is None:
        return
    print("[INFO] Menghentikan aplikasi Flask...")
    try:
        if sys.platform == "win32":
            process.terminate()
        else:
            process.send_signal(signal.SIGTERM)
        process.wait(timeout=10)
        print("[OK] Aplikasi Flask dihentikan.")
    except subprocess.TimeoutExpired:
        print("[WARNING] Proses tidak merespons, memaksa penghentian...")
        process.kill()
        process.wait()
        print("[OK] Aplikasi Flask dihentikan (forced).")
    except Exception as e:
        print(f"[ERROR] Gagal menghentikan Flask: {e}")


def run_pytest() -> int:
    """Jalankan PyTest dan kembalikan exit code."""
    print("[INFO] Menjalankan PyTest...")
    print("=" * 60)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v"],
        capture_output=False,
    )
    print("=" * 60)
    return result.returncode


def main():
    """Fungsi utama runner."""
    global FLASK_PROCESS

    print("=" * 60)
    print("RUNNER - Automation Testing")
    print("=" * 60)
    print(f"BASE_URL: {BASE_URL}")
    print(f"Health Endpoint: {HEALTH_ENDPOINT}")
    print("-" * 60)

    app_was_running = is_app_running()

    if app_was_running:
        print("[INFO] Aplikasi Flask sudah berjalan. Tidak akan menjalankan ulang.")
    else:
        print("[INFO] Aplikasi Flask belum berjalan. Menjalankan...")
        FLASK_PROCESS = start_flask()

        # Tunggu aplikasi siap
        if not wait_for_flask():
            print("[FAIL] Aplikasi tidak dapat dijalankan. Menghentikan.")
            stop_flask(FLASK_PROCESS)
            sys.exit(1)

    # Jalankan health check
    print("-" * 60)
    print("[INFO] Menjalankan health check...")
    try:
        response = requests.get(HEALTH_ENDPOINT, timeout=10)
        if response.status_code == 200 and response.json().get("status") == "healthy":
            print("[OK] Health check BERHASIL.")
        else:
            print(f"[FAIL] Health check gagal: {response.status_code}")
            if not app_was_running:
                stop_flask(FLASK_PROCESS)
            sys.exit(1)
    except Exception as e:
        print(f"[FAIL] Health check error: {e}")
        if not app_was_running:
            stop_flask(FLASK_PROCESS)
        sys.exit(1)

    # Jalankan PyTest
    print("-" * 60)
    exit_code = run_pytest()

    # Hentikan Flask jika kita yang menjalankan
    if not app_was_running:
        stop_flask(FLASK_PROCESS)

    print("-" * 60)
    if exit_code == 0:
        print("[HASIL] Semua pengujian BERHASIL.")
    else:
        print(f"[HASIL] Pengujian GAGAL (exit code: {exit_code}).")
    print("=" * 60)

    sys.exit(exit_code)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[INFO] Dihentikan oleh pengguna.")
        if FLASK_PROCESS is not None:
            stop_flask(FLASK_PROCESS)
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan: {e}")
        if FLASK_PROCESS is not None:
            stop_flask(FLASK_PROCESS)
        sys.exit(1)
