from playwright.sync_api import Page
from framework.ui.elements.label import Label
from pages.wikipedia_pages.wikipedia_base_page import WikiBasePage

class ArticlePage(WikiBasePage):
    def __init__(self, page: Page):
        super().__init__(page, Label(page, page.locator("body.ns-0.action-view #firstHeading"), 'Article page unique element'), 'Article Page')

