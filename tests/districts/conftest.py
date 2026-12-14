from typing import Generator

import pytest
from playwright.sync_api import Browser, Page

from tests.pages.districts.district_page import DistrictPage
from tests.support.auth import logged_in_page


@pytest.fixture(scope="session")
def auth_state(browser: Browser) -> dict:
    page = logged_in_page(browser)
    try:
        return page.context.storage_state()
    finally:
        page.context.close()


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict, auth_state: dict) -> dict:
    return {**browser_context_args, "storage_state": auth_state}


@pytest.fixture
def district(page: Page) -> Generator[DistrictPage, None, None]:
    district_page = DistrictPage(page)
    district_page.open()
    yield district_page
    district_page.cleanup()
