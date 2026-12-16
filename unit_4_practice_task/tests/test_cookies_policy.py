import pytest
import allure

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage


@allure.epic("User Inyerface Legal")
@allure.feature("Cookies Policy")
@pytest.mark.unit_4
class TestCookiesPolicy:
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Verify that the cookies consent banner appears on a fresh session\nand closes permanently after clicking 'Not really, no'.")
    def test_dismiss_cookies_banner(self, browser: Browser) -> None:
        browser.open_url(TEST_APP_URL)

        cookies_form = MainPage(browser.page).cookies_form
        cookies_form.wait_for_page_to_load()
        assert cookies_form.is_page_open()

        cookies_form.click_accept_cookies_button()
        assert not cookies_form.is_page_open()
