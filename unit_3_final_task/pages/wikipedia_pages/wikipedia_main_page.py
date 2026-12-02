from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.pages.base_page import BasePage
from pages.wikipedia_pages.components.search_form import SearchForm

class WikipediaMainPage(BasePage):
    def __init__(self, page: Page):
        self._search_form = SearchForm(page)
        super().__init__(page, self._search_form.container, 'Wikipedia main page')
        

    @step("Type a request to search and click the Search button")
    def search(self, query: str, language_code: str | None = None) -> None:
        self._search_form.search(query, language_code)
