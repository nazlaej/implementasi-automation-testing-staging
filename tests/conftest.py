"""
Konfigurasi pytest dan fixtures untuk Automation Testing.

Menyiapkan WebDriver Selenium, memuat environment variables,
dan menyediakan fixture untuk setiap test.
"""

import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Muat environment variables dari file .env (jika ada)
load_dotenv()


@pytest.fixture(scope="session")
def base_url():
    """Fixture yang mengembalikan BASE_URL dari environment variable."""
    url = os.getenv("BASE_URL", "http://127.0.0.1:5000")
    return url


@pytest.fixture(scope="session")
def browser():
    """Fixture yang mengembalikan nama browser dari environment variable."""
    return os.getenv("BROWSER", "chrome")


@pytest.fixture(scope="session")
def headless():
    """Fixture yang mengembalikan apakah browser dijalankan headless."""
    return os.getenv("HEADLESS", "true").lower() == "true"


@pytest.fixture
def driver(browser, headless):
    """
    Fixture WebDriver Selenium.

    - Menggunakan ChromeDriver yang dielola otomatis oleh webdriver-manager.
    - Mode headless dapat diatur melalui environment variable HEADLESS.
    - Browser ditutup setelah setiap test selesai.
    """
    if browser.lower() != "chrome":
        pytest.skip(f"Browser '{browser}' tidak didukung. Hanya Chrome yang tersedia.")

    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-infobars")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


@pytest.fixture
def test_user():
    """Fixture TEST_USER dari environment variable."""
    return os.getenv("TEST_USER", "testuser")


@pytest.fixture
def test_pass():
    """Fixture TEST_PASS dari environment variable."""
    return os.getenv("TEST_PASS", "testpass123")
