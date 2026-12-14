import allure
import pytest
from playwright.sync_api import expect

from tests.pages.districts import district_locators as loc
from tests.pages.districts.district_page import DistrictPage
from tests.support.district_data import district_name, district_number

pytestmark = pytest.mark.districts


class TestDistricts:
    @allure.id("TK-001")
    @allure.title("TK-001 — открытие окна создания района")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_dialog(self, district: DistrictPage) -> None:
        with allure.step("Открыть добавление района"):
            district.open_create()
        with allure.step("Проверить поля, таблицу и кнопки формы"):
            expect(district.name_input).to_be_visible()
            expect(district.number_input).to_be_visible()
            expect(district.save_button).to_be_visible()
            expect(district.page.get_by_role("button", name=loc.CANCEL, exact=True)).to_be_visible()
        district.cancel()


    @allure.id("TK-002")
    @allure.title("TK-002 — создание района")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_district(self, district: DistrictPage) -> None:
        name = district_name()
        with allure.step("Заполнить форму и создать район"):
            district.create(name, district_number())
        with allure.step("Проверить новую запись в таблице"):
            expect(district.row(name)).to_have_count(1)


    @allure.id("TK-003")
    @allure.title("TK-003 — сохранение созданного района после обновления страницы")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_persists(self, district: DistrictPage) -> None:
        with allure.step("Создать район"):
            name = district_name()
            district.create(name, district_number())
        with allure.step("Обновить страницу"):
            district.page.reload()
        with allure.step("Проверить сохранённую запись"):
            expect(district.row(name)).to_be_visible()


    @allure.id("TK-004")
    @allure.title("TK-004 — запрет создания района без названия")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_name_required(self, district: DistrictPage) -> None:
        with allure.step("Открыть форму и указать только номер"):
            district.open_create()
            district.number_input.fill(district_number())
        with allure.step("Проверить запрет сохранения"):
            expect(district.save_button).to_be_disabled()


    @allure.id("TK-005")
    @allure.title("TK-005 — запрет создания района с названием из пробелов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.xfail(strict=True, reason="BUG-001: сайт разрешает название из одних пробелов")
    def test_whitespace_name_rejected(self, district: DistrictPage) -> None:
        with allure.step("Заполнить название пробелами и указать номер"):
            district.open_create()
            district.fill("   ", district_number())
            district.name_input.blur()
        with allure.step("Проверить запрет сохранения пустого после trim названия"):
            expect(district.save_button).to_be_disabled()


    @allure.id("TK-006")
    @allure.title("TK-006 — запрет создания района без номера в списке")
    @allure.severity(allure.severity_level.NORMAL)
    def test_number_required(self, district: DistrictPage) -> None:
        with allure.step("Открыть форму и указать только название"):
            district.open_create()
            district.name_input.fill(district_name())
            district.number_input.fill("")
        with allure.step("Проверить запрет сохранения"):
            expect(district.save_button).to_be_disabled()


    @allure.id("TK-007")
    @allure.title("TK-007 — отмена создания района")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cancel_create(self, district: DistrictPage) -> None:
        name = district_name()
        with allure.step("Заполнить форму и отменить создание"):
            district.open_create()
            district.fill(name, district_number())
            district.cancel()
        with allure.step("Проверить отсутствие записи"):
            expect(district.row(name)).to_have_count(0)


    @allure.id("TK-008")
    @allure.title("TK-008 — редактирование названия района")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_edit_district(self, district: DistrictPage) -> None:
        old_name, new_name = district_name(), district_name()
        with allure.step("Создать исходный район"):
            district.create(old_name, district_number())
        district.owned_names.append(new_name)
        with allure.step("Изменить название"):
            district.edit(old_name)
            district.fill(new_name, district_number())
            district.save()
        with allure.step("Проверить новое и отсутствие старого значения"):
            expect(district.row(new_name)).to_be_visible()
            expect(district.row(old_name)).to_have_count(0)


    @allure.id("TK-009")
    @allure.title("TK-009 — отмена редактирования района")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cancel_edit(self, district: DistrictPage) -> None:
        old_name, new_name = district_name(), district_name()
        with allure.step("Создать исходный район"):
            district.create(old_name, district_number())
        with allure.step("Изменить название и отменить редактирование"):
            district.edit(old_name)
            district.name_input.fill(new_name)
            district.cancel()
        with allure.step("Проверить прежнее значение"):
            expect(district.row(old_name)).to_be_visible()
            expect(district.row(new_name)).to_have_count(0)


    @allure.id("TK-010")
    @allure.title("TK-010 — отказ от удаления")
    @allure.severity(allure.severity_level.NORMAL)
    def test_reject_delete(self, district: DistrictPage) -> None:
        with allure.step("Создать район"):
            name = district_name()
            district.create(name, district_number())
        with allure.step("Выбрать район и отказаться от удаления"):
            district.select(name)
            district.request_delete()
            district.reject_delete()
        with allure.step("Проверить, что район остался"):
            expect(district.row(name)).to_be_visible()


    @allure.id("TK-011")
    @allure.title("TK-011 — удаление района")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_district(self, district: DistrictPage) -> None:
        with allure.step("Создать район"):
            name = district_name()
            district.create(name, district_number())
        with allure.step("Выбрать район и подтвердить удаление"):
            district.select(name)
            district.request_delete()
            district.confirm_delete()
        with allure.step("Проверить отсутствие записи после обновления"):
            district.page.reload()
            expect(district.row(name)).to_have_count(0)


    @allure.id("TK-012")
    @allure.title("TK-012 — выбор вида добавляемого параметра «Район»")
    @allure.severity(allure.severity_level.MINOR)
    def test_select_district_kind(self, district: DistrictPage) -> None:
        with allure.step("Открыть меню добавления и проверить вид «Район»"):
            district.open_add_menu()
            expect(district.page.get_by_role("menuitem", name=loc.CREATE_KIND, exact=True)).to_be_visible()
        with allure.step("Выбрать «Район»"):
            district.page.get_by_role("menuitem", name=loc.CREATE_KIND, exact=True).click()
        with allure.step("Проверить форму выбранного параметра"):
            expect(district.name_input).to_be_visible()
            expect(district.number_input).to_be_visible()
