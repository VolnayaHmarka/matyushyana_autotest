import pytest

from configs.settings import WIKIPEDIA_URL
from framework.ui.browser.browser import Browser
from pages.wikipedia_pages.wikipedia_main_page import WikipediaMainPage
from pages.wikipedia_pages.article_page import ArticlePage

SEARCH_REQUEST_TEXT = 'Gabriel García Márquez'
SEARCH_LANGUAGE = 'es'
SPANISH_WIKIPEDIA_URL = 'https://es.wikipedia.org'

class TestSearchLanguage:

    @pytest.mark.search_language
    def test_search_language(self, browser: Browser):
        browser.open_url(WIKIPEDIA_URL)

        main_page = WikipediaMainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True 

        main_page.search(SEARCH_REQUEST_TEXT, language_code=SEARCH_LANGUAGE)

        article_page = ArticlePage(browser.page)
        article_page.wait_for_page_to_load()
        assert article_page.is_page_open() is True 
        assert browser.get_current_url().startswith(SPANISH_WIKIPEDIA_URL), "Article is not opened on Spanish Wikipedia"

        assert article_page.get_heading_text() == SEARCH_REQUEST_TEXT, f"Expected article page with the title {SEARCH_REQUEST_TEXT}"
