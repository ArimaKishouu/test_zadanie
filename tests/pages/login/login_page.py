from playwright.sync_api import Page, expect

from tests.pages.login import login_locators as loc

BASE_URL = "https://demo.app.stack-it.ru"


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def sign_in(self, username: str, password: str) -> None:
        self.page.goto(f"{BASE_URL}/fl/accounts")
        with self.page.expect_popup() as popup_info:
            self.page.get_by_role("button", name="Войти или зарегистрироваться").click()
        popup = popup_info.value
        popup.locator(loc.USERNAME).first.fill(username)
        popup.locator(loc.PASSWORD).first.fill(password)
        popup.get_by_role("button", name=loc.SIGN_IN, exact=True).click()
        expect(self.page.get_by_text("Адреса проживающих").first).to_be_visible()
