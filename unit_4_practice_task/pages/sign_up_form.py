import allure
from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.checkbox import Checkbox
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

DOMAIN_ITEM_LOCATOR_TEMPLATE = "//div[contains(@class,'dropdown__list-item') and normalize-space(text())='{domain}']"


class SignUpForm(BasePage):
    def __init__(self, page: Page):
        unique_element = Input(page, page.get_by_placeholder("Choose Password"), "Sign Up form unique element")
        super().__init__(page, unique_element, "Sign Up Form")
        self._password_input = Input(page, page.get_by_placeholder("Choose Password"), "Password input")
        self._email_input = Input(page, page.get_by_placeholder("Your email"), "Email input")
        self._domain_input = Input(page, page.get_by_placeholder("Domain"), "Domain input")
        self._domain_dropdown_opener = Button(
            page,
            "//div[contains(@class,'login-form')]//div[contains(@class,'opener')]",
            "Domain dropdown opener",
        )
        self._next_button = Button(
            page,
            "//div[contains(@class,'login-form')]//a[text()='Next']",
            "Next button",
        )
        self._accept_terms_checkbox = Checkbox(
            page,
            "label[for='accept-terms-conditions']",
            "Accept terms and conditions checkbox",
        )
        self._page_indicator = Label(page, "div.page-indicator", "Page indicator")

    @allure.step("Enter password: {password}")
    def type_password(self, password: str) -> None:
        self._password_input.type_text_with_clear(password)

    @allure.step("Enter email: {email}")
    def type_email(self, email: str) -> None:
        self._email_input.type_text_with_clear(email)

    @allure.step("Enter domain: {domain}")
    def type_domain(self, domain: str) -> None:
        self._domain_input.type_text_with_clear(domain)

    @allure.step("Select domain: {domain}")
    def select_domain(self, domain: str) -> None:
        self._domain_dropdown_opener.click()
        self._domain_dropdown_item(domain).click()

    @allure.step("Uncheck 'I do not accept the Terms & Conditions'")
    def accept_terms_conditions(self) -> None:
        self._accept_terms_checkbox.click()

    @allure.step("Click the Next button")
    def click_next_button(self) -> None:
        self._next_button.click()

    @allure.step("Check Card 2 (avatar and interests) is opened; page indicator shows '2 / 4'")
    def get_page_indicator_text(self) -> str:
        return self._page_indicator.get_text()

    def _domain_dropdown_item(self, domain: str) -> Button:
        return Button(
            self.page,
            DOMAIN_ITEM_LOCATOR_TEMPLATE.format(domain=domain),
            f"'{domain}' domain dropdown item",
        )
