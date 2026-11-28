"""
Base Page Object - Kelas dasar untuk semua halaman dalam Page Object Model.

Menyediakan metode umum yang dapat digunakan oleh semua page object.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    """Kelas dasar untuk semua page object."""

    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)

    def open(self, path: str = ""):
        """Buka URL dengan path tertentu."""
        url = self.base_url.rstrip("/") + "/" + path.lstrip("/")
        self.driver.get(url)

    def find(self, locator: tuple, timeout: int = 10):
        """Temukan elemen dengan explicit wait."""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_clickable(self, locator: tuple, timeout: int = 10):
        """Temukan elemen yang dapat diklik."""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator: tuple):
        """Klik elemen setelah menunggu hingga dapat diklik."""
        element = self.find_clickable(locator)
        element.click()

    def type_text(self, locator: tuple, text: str):
        """Ketik teks ke dalam input field."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Ambil teks dari elemen."""
        element = self.find(locator)
        return element.text

    def is_element_present(self, locator: tuple, timeout: int = 5) -> bool:
        """Cek apakah elemen ada dalam waktu timeout tertentu."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def get_title(self) -> str:
        """Ambil title halaman."""
        return self.driver.title

    def get_current_url(self) -> str:
        """Ambil URL halaman saat ini."""
        return self.driver.current_url
