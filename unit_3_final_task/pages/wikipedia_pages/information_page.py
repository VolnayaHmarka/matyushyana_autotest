from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.label import Label
from pages.wikipedia_pages.wikipedia_base_page import WikiBasePage

class InformationPage(WikiBasePage):
    def __init__(self, page: Page):
        self._unique_element = Label(page, page.get_by_role('heading', name='Information for'), 'Information page unique element')
        super().__init__(page, self._unique_element, 'Information Page')