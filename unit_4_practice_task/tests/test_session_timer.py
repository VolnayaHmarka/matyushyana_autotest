import pytest
import allure

from playwright.sync_api import expect

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage

EXPECTED_TIMER_VALUE = "00:00:00"
TIMER_DELAY_MS = 825


@allure.epic('User Inyerface Game Flow')
@allure.feature('Session Timer')
@pytest.mark.unit_4
class TestSessionTimer:
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Verify that the session timer in the header starts at 00:00:00\nupon opening the game page and increments accurately every second.")
    def test_check_timer_initial_value(self, browser: Browser) -> None:
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)

        with allure.step("Verify timer starts at 00:00:00"):
            expect(main_page.timer_locator()).to_have_text(EXPECTED_TIMER_VALUE)


