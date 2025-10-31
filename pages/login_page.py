from selenium.common import exceptions as sel_exceptions
from .base_page import BasePage

class LoginPage(BasePage):
    URL = "https://v2.zenclass.in/login"
    USERNAME = 'input[name="email"]'
    PASSWORD = 'input[name="password"]'
    SUBMIT = 'button[type="submit"]'
    LOGIN_ERROR = '.error, .alert, .toast, .invalid-feedback'

    def go(self):
        self.page.goto(self.URL)
        self.wait_for(self.USERNAME, timeout=8000)

    def enter_username(self, username: str):
        el = self.wait_for(self.USERNAME)
        el.fill(username)

    def enter_password(self, password: str):
        el = self.wait_for(self.PASSWORD)
        el.fill(password)

    def click_submit(self):
        btn = self.wait_for(self.SUBMIT)
        if not btn.is_enabled():
            raise sel_exceptions.ElementNotInteractableException("Login submit button is not enabled")
        btn.click()

    def get_error_text(self):
        try:
            err = self.page.query_selector(self.LOGIN_ERROR)
            return err.inner_text().strip() if err else ""
        except Exception:
            return ""
