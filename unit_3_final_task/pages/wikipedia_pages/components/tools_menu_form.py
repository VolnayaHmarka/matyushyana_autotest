from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.pages.base_page import BasePage


class ToolsMenuForm(BasePage):
    """'Tools' dropdown in the header of every wiki page."""

    def __init__(self, page: Page):
        toggle_button = Button(page, page.locator('#vector-page-tools-dropdown-checkbox'), 'Tools menu toggle')
        super().__init__(page, toggle_button, 'Tools menu form')
        self._toggle_button = toggle_button
        self._download_as_pdf_link = Button(page, page.locator('#coll-download-as-rl a'), 'Download as PDF link')
        self._page_information_link = Button(page, page.locator('#t-info a'), 'Page information link')

    def open_download_as_pdf(self) -> None:
        self._toggle_button.click()
        self._download_as_pdf_link.click()

    def open_page_information(self) -> None:
        self._toggle_button.click()
        self._page_information_link.click()