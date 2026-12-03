from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.pages.base_page import BasePage
from framework.ui.elements.dropdown import Dropdown
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.elements.button import Button

class WikipediaMainPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.locator('h1.central-textlogo-wrapper'), 'Wikipedia portal logo')
        super().__init__(page, unique_element, 'Wikipedia main page')
        self._query_input = Input(page, page.get_by_role("searchbox", name="Search Wikipedia"), 'Search query input')
        self._language_dropdown = Dropdown(page, page.get_by_role("combobox"), 'Search language dropdown')
        self._submit_button = Button(page, page.get_by_role("button", name="Search"), 'Search submit button')
        

    @step("Type a request to search and click the Search button")
    def search(self, query: str, language_code: str | None = None) -> None:
            self._query_input.type_text_with_clear(query)
            if language_code:
                self._language_dropdown.select_option(language_code)
            self._submit_button.click()
