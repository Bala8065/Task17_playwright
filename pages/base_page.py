from playwright.sync_api import Page, TimeoutError as PWTimeoutError
from selenium.common import exceptions as sel_exceptions

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def wait_for(self, selector: str, timeout: int = 5000):
        try:
            return self.page.wait_for_selector(selector, timeout=timeout)
        except PWTimeoutError as e:
            raise sel_exceptions.NoSuchElementException(f"Element not found: {selector}") from e

    def is_visible(self, selector: str, timeout: int = 3000) -> bool:
        try:
            el = self.wait_for(selector, timeout=timeout)
            return el.is_visible()
        except sel_exceptions.NoSuchElementException:
            return False
