from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.base_element import BaseElement
from framework.ui.pages.base_page import BasePage
from framework.ui.elements.label import Label
from pages.wikipedia_pages.components.tools_menu_form import ToolsMenuForm


class WikiBasePage(BasePage):
    """Base page for wiki pages that have the Tools menu (article, special and action pages)."""

    def __init__(self, page: Page, unique_element: BaseElement, name: str):
        super().__init__(page, unique_element, name)
        self._tools_menu_form = ToolsMenuForm(page)
        self._heading = Label(page, page.locator('#firstHeading'), 'Page heading')

    @step("Click 'Download as PDF' button")
    def open_download_as_pdf(self) -> None:
        self._tools_menu_form.open_download_as_pdf()

    @step("Click 'Page information' button")
    def open_page_information(self) -> None:
        self._tools_menu_form.open_page_information()

    @step("Get page heading")
    def get_heading_text(self) -> str:
        return self._heading.get_text()