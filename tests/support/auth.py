import os

from playwright.sync_api import Browser, Page, expect

from tests.pages.login.login_page import LoginPage


def credentials() -> tuple[str, str]:
    username = os.environ.get("TEST_USERNAME")
    password = os.environ.get("TEST_PASSWORD")
    if not username or not password:
        raise RuntimeError("Укажите TEST_USERNAME и TEST_PASSWORD в переменных окружения")
    return username, password


def logged_in_page(browser: Browser) -> Page:
    page = browser.new_page()
    LoginPage(page).sign_in(*credentials())
    expect(page.get_by_text("Адреса проживающих").first).to_be_visible()
    return page
