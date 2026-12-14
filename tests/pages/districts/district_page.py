import re

from playwright.sync_api import Locator, Page, TimeoutError as PlaywrightTimeoutError, expect

from tests.pages.districts import district_locators as loc
from tests.pages.login.login_page import BASE_URL


class DistrictPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.owned_names: list[str] = []

    def open(self) -> None:
        self.page.goto(f"{BASE_URL}/fl/accounts")
        expect(self.page.get_by_text("Адреса проживающих").first).to_be_visible()

    def open_create(self) -> None:
        self.open_add_menu()
        self.page.get_by_role("menuitem", name=loc.CREATE_KIND, exact=True).click()
        expect(self.page.locator(loc.NAME)).to_be_visible()

    def open_add_menu(self) -> None:
        self.page.locator(loc.ADD).first.click()

    @property
    def name_input(self) -> Locator:
        return self.page.locator(loc.NAME)

    @property
    def number_input(self) -> Locator:
        return self.page.locator(loc.NUMBER)

    @property
    def save_button(self) -> Locator:
        return self.page.get_by_role("dialog").locator(loc.SAVE)

    def fill(self, name: str, number: str) -> None:
        for _ in range(3):
            if self.name_input.input_value() != name:
                self.name_input.fill(name)
            if self.number_input.input_value() != number:
                self.number_input.fill(number)
            if self.name_input.input_value() == name and self.number_input.input_value() == number:
                return

    def save(self) -> None:
        dialog = self.page.get_by_role("dialog")
        expect(self.save_button).to_be_enabled()
        self.save_button.click()
        expect(dialog).to_be_hidden(timeout=30_000)

    def cancel(self) -> None:
        self.page.get_by_role("button", name=loc.CANCEL, exact=True).click()

    def create(self, name: str, number: str) -> None:
        self.owned_names.append(name)
        self.open_create()
        self.fill(name, number)
        expect(self.name_input).to_have_value(name)
        expect(self.number_input).to_have_value(number)
        self.save()
        expect(self.row(name)).to_be_visible(timeout=15_000)

    def row(self, name: str) -> Locator:
        return self.page.locator(loc.ROW).filter(
            has=self.page.locator("td").filter(
                has_text=re.compile(rf"^\s*{re.escape(name)}\s*$")
            )
        )

    def edit(self, name: str) -> None:
        self.row(name).get_by_role("button").last.click()
        expect(self.name_input).to_be_visible()

    def select(self, name: str) -> None:
        expect(self.row(name)).to_have_count(1)
        for checkbox in self.page.locator(f"{loc.ROW_CHECKBOX}:checked").all():
            checkbox.uncheck(force=True)
        self.row(name).locator(loc.ROW_CHECKBOX).check(force=True)
        expect(self.page.locator(f"{loc.ROW_CHECKBOX}:checked")).to_have_count(1)

    def request_delete(self) -> None:
        self.page.get_by_role("button", name=loc.DELETE, exact=True).click()

    def confirm_delete(self) -> None:
        self.page.get_by_role("button", name=loc.CONFIRM, exact=True).click()

    def reject_delete(self) -> None:
        self.page.get_by_role("button", name=loc.REJECT, exact=True).click()

    def cleanup(self) -> None:
        dialog = self.page.get_by_role("dialog")
        if dialog.count():
            cancel = dialog.get_by_role("button", name=loc.CANCEL, exact=True)
            reject = dialog.get_by_role("button", name=loc.REJECT, exact=True)
            if cancel.count():
                cancel.click()
                expect(dialog).to_have_count(0)
            elif reject.count():
                reject.click()
                expect(dialog).to_have_count(0)

        if not self.owned_names:
            return

        if self.page.url.split("?", 1)[0].rstrip("/") != f"{BASE_URL}/fl/accounts":
            self.open()
        for name in dict.fromkeys(self.owned_names):
            try:
                self.row(name).wait_for(state="visible", timeout=5000)
            except PlaywrightTimeoutError:
                continue
            self.select(name)
            self.request_delete()
            self.confirm_delete()
            self.page.reload()
            expect(self.row(name)).to_have_count(0)
