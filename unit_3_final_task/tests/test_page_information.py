import pytest

from configs.settings import WIKIPEDIA_URL
from framework.ui.browser.browser import Browser
from pages.wikipedia_pages.wikipedia_main_page import WikipediaMainPage
from pages.wikipedia_pages.article_page import ArticlePage
from pages.wikipedia_pages.information_page import InformationPage

SEARCH_REQUEST_TEXT = 'Bengal tiger'

class TestPageInformation:

    @pytest.mark.page_information
    def test_page_information(self, browser: Browser):
        browser.open_url(WIKIPEDIA_URL)

        main_page = WikipediaMainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True 

        main_page.search(SEARCH_REQUEST_TEXT)

        article_page = ArticlePage(browser.page)
        article_page.wait_for_page_to_load()
        assert article_page.is_page_open() is True 

        article_page.open_page_information()

        information_page = InformationPage(browser.page)
        information_page.wait_for_page_to_load()
        assert information_page.is_page_open() is True 

        page_title = information_page.get_heading_text()
        expected_title = f'Information for "{SEARCH_REQUEST_TEXT}"'
        assert page_title == expected_title, f"Page title '{page_title}' differs from expected '{expected_title}'"