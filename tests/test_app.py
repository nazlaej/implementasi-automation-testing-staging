"""
Automation Testing untuk Aplikasi Kontak.

Skenario pengujian:
1. test_homepage_loads - Halaman beranda dapat diakses dan menampilkan judul
2. test_homepage_navigation - Navigasi antar halaman berfungsi
3. test_about_page_loads - Halaman tentang dapat diakses
4. test_contact_page_loads - Halaman form kontak dapat diakses
5. test_contact_form_success - Pengiriman form dengan data valid berhasil
6. test_contact_form_missing_name - Validasi nama wajib diisi
7. test_contact_form_invalid_email - Validasi format email
8. test_contact_form_short_message - Validasi panjang pesan minimal
9. test_success_page_shows_data - Halaman sukses menampilkan data yang dikirim
10. test_health_endpoint - Health check endpoint mengembalikan status healthy
"""

import os
import re
import pytest
import requests
from dotenv import load_dotenv
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

load_dotenv()


class TestHomepage:
    """Test untuk halaman beranda."""

    def test_homepage_loads(self, driver, base_url):
        """Halaman beranda harus dapat diakses dan menampilkan judul yang benar."""
        driver.get(base_url)
        assert "Aplikasi Kontak" in driver.title
        assert "Selamat Datang" in driver.page_source

    def test_homepage_has_navigation(self, driver, base_url):
        """Halaman beranda harus memiliki navigasi ke semua halaman."""
        driver.get(base_url)
        # Cek link navigasi ada
        nav_links = driver.find_elements(By.CSS_SELECTOR, "nav a")
        assert len(nav_links) >= 3, "Navigasi harus memiliki minimal 3 link"
        # Cek tombol "Kirim Pesan" ada
        send_btn = driver.find_element(By.LINK_TEXT, "Kirim Pesan")
        assert send_btn.is_displayed()

    def test_homepage_navigation_works(self, driver, base_url):
        """Navigasi dari beranda ke halaman lain harus berfungsi."""
        driver.get(base_url)
        # Klik link "Tentang"
        about_link = driver.find_element(By.LINK_TEXT, "Tentang")
        about_link.click()
        WebDriverWait(driver, 10).until(EC.url_contains("/about"))
        assert "/about" in driver.current_url
        assert "Tentang Aplikasi" in driver.page_source


class TestAboutPage:
    """Test untuk halaman tentang."""

    def test_about_page_loads(self, driver, base_url):
        """Halaman tentang harus dapat diakses dan menampilkan informasi."""
        driver.get(base_url + "/about")
        assert "Tentang Aplikasi" in driver.page_source
        assert "Teknologi yang digunakan" in driver.page_source

    def test_about_page_has_navigation(self, driver, base_url):
        """Halaman tentang harus memiliki navigasi."""
        driver.get(base_url + "/about")
        nav_links = driver.find_elements(By.CSS_SELECTOR, "nav a")
        assert len(nav_links) >= 3


class TestContactPage:
    """Test untuk halaman form kontak."""

    def test_contact_page_loads(self, driver, base_url):
        """Halaman form kontak harus dapat diakses."""
        driver.get(base_url + "/contact")
        assert "Form Kontak" in driver.page_source
        # Cek form elements ada
        assert driver.find_element(By.ID, "nama").is_displayed()
        assert driver.find_element(By.ID, "email").is_displayed()
        assert driver.find_element(By.ID, "subjek").is_displayed()
        assert driver.find_element(By.ID, "pesan").is_displayed()

    def test_contact_form_success(self, driver, base_url):
        """Pengiriman form dengan data valid harus berhasil."""
        driver.get(base_url + "/contact")

        # Isi form
        driver.find_element(By.ID, "nama").send_keys("Test User Automation")
        driver.find_element(By.ID, "email").send_keys("test@example.com")
        driver.find_element(By.ID, "subjek").send_keys("Test Automation")
        driver.find_element(By.ID, "pesan").send_keys("Ini adalah pesan test automation yang cukup panjang.")

        # Submit form
        submit_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()

        # Tunggu redirect ke halaman sukses
        WebDriverWait(driver, 10).until(EC.url_contains("/success"))
        assert "/success" in driver.current_url
        assert "Pesan Berhasil Terkirim" in driver.page_source
        assert "Test User Automation" in driver.page_source

    def test_contact_form_missing_name(self, driver, base_url):
        """Form tanpa nama harus ditolak dengan pesan error."""
        driver.get(base_url + "/contact")

        # Isi form tanpa nama
        driver.find_element(By.ID, "email").send_keys("test@example.com")
        driver.find_element(By.ID, "subjek").send_keys("Test Subject")
        driver.find_element(By.ID, "pesan").send_keys("Ini adalah pesan test yang cukup panjang.")

        # Submit menggunakan JavaScript (bypass validasi browser)
        driver.execute_script("document.querySelector('form').submit();")

        # Harus tetap di halaman form dengan pesan error
        WebDriverWait(driver, 5).until(lambda d: "/contact" in d.current_url)
        assert "/contact" in driver.current_url
        page_source = driver.page_source.lower()
        assert "wajib diisi" in page_source or "kesalahan" in page_source

    def test_contact_form_invalid_email(self, driver, base_url):
        """Form dengan email tidak valid harus ditolak."""
        driver.get(base_url + "/contact")

        # Isi form dengan email tidak valid
        driver.find_element(By.ID, "nama").send_keys("Test User")
        driver.find_element(By.ID, "email").send_keys("email-tidak-valid")
        driver.find_element(By.ID, "subjek").send_keys("Test Subject")
        driver.find_element(By.ID, "pesan").send_keys("Ini adalah pesan test yang cukup panjang.")

        # Submit menggunakan JavaScript
        driver.execute_script("document.querySelector('form').submit();")

        # Harus tetap di halaman form dengan pesan error
        WebDriverWait(driver, 5).until(lambda d: "/contact" in d.current_url)
        page_source = driver.page_source.lower()
        assert "email" in page_source and ("valid" in page_source or "kesalahan" in page_source)

    def test_contact_form_short_message(self, driver, base_url):
        """Form dengan pesan terlalu pendek harus ditolak."""
        driver.get(base_url + "/contact")

        # Isi form dengan pesan pendek
        driver.find_element(By.ID, "nama").send_keys("Test User")
        driver.find_element(By.ID, "email").send_keys("test@example.com")
        driver.find_element(By.ID, "subjek").send_keys("Test Subject")
        driver.find_element(By.ID, "pesan").send_keys("Pendek")

        # Submit menggunakan JavaScript
        driver.execute_script("document.querySelector('form').submit();")

        # Harus tetap di halaman form dengan pesan error
        WebDriverWait(driver, 5).until(lambda d: "/contact" in d.current_url)
        page_source = driver.page_source.lower()
        assert "10 karakter" in page_source or "kesalahan" in page_source

    def test_success_page_shows_data(self, driver, base_url):
        """Halaman sukses harus menampilkan data yang dikirim."""
        driver.get(base_url + "/contact")

        # Isi form
        test_name = "Verifikasi Data Test"
        test_email = "verify@test.com"
        test_subject = "Verifikasi"
        test_message = "Pesan verifikasi untuk memastikan data ditampilkan dengan benar."

        driver.find_element(By.ID, "nama").send_keys(test_name)
        driver.find_element(By.ID, "email").send_keys(test_email)
        driver.find_element(By.ID, "subjek").send_keys(test_subject)
        driver.find_element(By.ID, "pesan").send_keys(test_message)

        # Submit
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        # Verifikasi halaman sukses
        WebDriverWait(driver, 10).until(EC.url_contains("/success"))
        page_source = driver.page_source
        assert test_name in page_source
        assert test_email in page_source
        assert test_subject in page_source
        assert test_message in page_source


class TestHealthEndpoint:
    """Test untuk health check endpoint."""

    def test_health_endpoint_returns_healthy(self, base_url):
        """Endpoint /health harus mengembalikan status healthy."""
        response = requests.get(f"{base_url}/health", timeout=10)
        assert response.status_code == 200
        data = response.json()
        assert data.get("status") == "healthy"
        assert data.get("service") == "aplikasi-kontak"
