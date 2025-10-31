from selenium.common import exceptions as sel_exceptions
from .login_page import LoginPage
from .base_page import BasePage

class DashboardPage(BasePage):
    PROFILE_MENU = 'button[aria-label="Profile"], .profile, .user-menu, .header-profile'
    LOGOUT_BUTTON = 'text=Logout, button:has-text("Logout"), a:has-text("Logout")'
    DASHBOARD_IDENTIFIER = 'text=Dashboard, .dashboard, .welcome'

    def is_logged_in(self) -> bool:
        return self.is_visible(self.DASHBOARD_IDENTIFIER, timeout=7000)

    def logout(self):
        try:
            if self.is_visible(self.PROFILE_MENU, timeout=2000):
                self.page.click(self.PROFILE_MENU)
                self.wait_for(self.LOGOUT_BUTTON, timeout=4000).click()
            else:
                self.wait_for(self.LOGOUT_BUTTON, timeout=4000).click()
            self.wait_for(LoginPage.USERNAME, timeout=8000)
        except sel_exceptions.NoSuchElementException:
            raise sel_exceptions.ElementNotInteractableException("Logout flow failed - elements not found")
