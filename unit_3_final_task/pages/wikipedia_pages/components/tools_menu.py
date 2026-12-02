from playwright.sync_api import Page

from framework.ui.elements.button import Button


class ToolsMenu:
    """'Tools' dropdown in the header of every wiki page."""

    def __init__(self, page: Page):
        self._toggle = Button(page, page.locator('#vector-page-tools-dropdown-checkbox'), 'Tools menu toggle')
        self._download_as_pdf_link = Button(page, page.locator('#coll-download-as-rl a'), 'Download as PDF link')
        self._page_information_link = Button(page, page.locator('#t-info a'), 'Page information link')

    def open_download_as_pdf(self) -> None:
        self._toggle.click()
        self._download_as_pdf_link.click()

    def open_page_information(self) -> None:
        self._toggle.click()
        self._page_information_link.click()