import time
import pytest
import allure
from playwright.sync_api import sync_playwright
from selenium.common import exceptions as sel_exceptions
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

VALID_USERNAME = "bala8065@gmail.com"
VALID_PASSWORD = "Bala@8065"
INVALID_PASSWORD = "WrongPass123"

@pytest.fixture(scope="function")
def browser_page():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

@allure.feature("Zenclass Login")
@allure.story("Successful login")
def test_successful_login(browser_page):
    page = browser_page
    login = LoginPage(page)
    dashboard = DashboardPage(page)

    login.go()
    login.enter_username(VALID_USERNAME)
    login.enter_password(VALID_PASSWORD)
    login.click_submit()
    assert dashboard.is_logged_in()
    allure.attach(page.screenshot(), name="dashboard", attachment_type=allure.attachment_type.PNG)

@allure.feature("Zenclass Login")
@allure.story("Unsuccessful login")
def test_unsuccessful_login(browser_page):
    page = browser_page
    login = LoginPage(page)
    login.go()
    login.enter_username(VALID_USERNAME)
    login.enter_password(INVALID_PASSWORD)
    login.click_submit()
    time.sleep(1)
    assert login.get_error_text() != ""
    allure.attach(page.screenshot(), name="login_error", attachment_type=allure.attachment_type.PNG)

@allure.feature("Zenclass Login")
@allure.story("Validate input fields")
def test_validate_inputs(browser_page):
    page = browser_page
    login = LoginPage(page)
    login.go()
    assert login.is_visible(LoginPage.USERNAME)
    assert login.is_visible(LoginPage.PASSWORD)

@allure.feature("Zenclass Login")
@allure.story("Validate submit button")
def test_validate_submit_button(browser_page):
    page = browser_page
    login = LoginPage(page)
    login.go()
    btn = login.wait_for(LoginPage.SUBMIT)
    assert btn.is_enabled()

@allure.feature("Zenclass Logout")
@allure.story("Validate logout functionality")
def test_logout(browser_page):
    page = browser_page
    login = LoginPage(page)
    dashboard = DashboardPage(page)
    login.go()
    login.enter_username(VALID_USERNAME)
    login.enter_password(VALID_PASSWORD)
    login.click_submit()
    assert dashboard.is_logged_in()
    dashboard.logout()
    assert login.is_visible(LoginPage.USERNAME)
    allure.attach(page.screenshot(), name="after_logout", attachment_type=allure.attachment_type.PNG)
