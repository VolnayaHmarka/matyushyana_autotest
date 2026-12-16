## Prompt:
Help me to write a pytest fixture or a pytest_runtest_makereport hook in that: Automatically takes a screenshot when a test fails Saves the page source (DOM) at the point of failure Attaches both to the Allure report. If you need any additional information ask me

## AI answer:

Implementation (conftest.py)

This implementation assumes you are using Selenium WebDriver with a fixture named driver (if you use Playwright or a different fixture name, see the notes below).
python
import allure
import pytest


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # Check if the test failed during the execution phase ("call")
    if rep.when == "call" and rep.failed:
        # Retrieve the WebDriver instance from the test's fixtures
        driver = item.funcargs.get("driver")

        if driver is not None:
            # 1. Take screenshot and attach to Allure
            try:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name="Screenshot on Failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as e:
                print(f"Failed to capture screenshot: {e}")

            # 2. Save page source (DOM) and attach to Allure
            try:
                page_source = driver.page_source
                allure.attach(
                    page_source,
                    name="Page Source (DOM) on Failure",
                    attachment_type=allure.attachment_type.HTML,
                )
            except Exception as e:
                print(f"Failed to capture page source: {e}")
Используйте код с осторожностью.

How It Works

• hookwrapper=True: Allows the hook to run after the test finishes executing so it can inspect the result.
• rep.when == "call": Ensures it only captures artifacts if the actual test body fails (ignoring failures during setup or teardown).
• item.funcargs.get("driver"): Safely looks up your browser fixture from the failing test without crashing tests that don't use a browser (like unit or API tests).
• allure.attach(...): Directly streams the PNG bytes and HTML string into your Allure report without needing to save temporary files to disk first.

If you'd like me to adjust the code to match your exact setup, let me know:
• Your automation framework (Selenium, Playwright, Appium, etc.)
• Your browser fixture name (e.g., driver, browser, page)
• Whether you also want to capture failures during setup/teardown

## Prompt:
I use Playwright. My browser fixture name is browser.Now I don't need capture failures during setup/teardown.
Here is what my conftest.py file contains:

def _get_browser(playwright: Playwright, browser_type: SupportedBrowser, headless: bool = False) -> Browser:
 browser_map = {
 SupportedBrowser.FIREFOX: playwright.firefox,
 SupportedBrowser.WEBKIT: playwright.webkit,
 SupportedBrowser.CHROMIUM: playwright.chromium
 }
 browser = browser_map.get(browser_type, playwright.chromium)
 browser_instance = browser.launch(headless=headless)
 context = browser_instance.new_context(viewport=DEFAULT_VIEWPORT_SIZE)
 context.set_default_timeout(Timeouts.EXPLICIT_WAIT)
 context.set_default_navigation_timeout(Timeouts.WAIT_PAGE_LOAD)

 page = context.new_page()

 custom_browser = Browser(page)
 return custom_browser


def pytest_addoption(parser: pytest.Parser) -> None:
 parser.addoption("--browser", action="store", default=SupportedBrowser.CHROMIUM.value,
 help="Choose a browser: chromium, firefox, webkit")
 parser.addoption("--headless", action="store_true", help="Run browser in headless mode")
 parser.addoption("--config", default=DEFAULT_CONFIGURATION_FILE,
 help="Path to config file relative to the project root directory")


@pytest.hookimpl(tryfirst=True)
def pytest_configure():
 logger.setup_logger()
 logging.info("Test logging successfully configured for test execution.")


@pytest.fixture
def browser(request):
 browser_channel = request.config.getoption("--browser")
 headless = request.config.getoption("--headless")

 with sync_playwright() as playwright:
 browser_instance = _get_browser(playwright, SupportedBrowser(browser_channel), headless)
 yield browser_instance

 browser_instance.page.close()
 browser_instance.page.context.browser.close()


## AI answer:
Because your browser fixture yields a custom wrapper class (Browser(page)) where the underlying Playwright Page object is stored at browser.page (as seen in browser_instance.page.close()), you should call .screenshot() and .content() on browser.page.
Here is the updated pytest_runtest_makereport hook to add directly to your conftest.py:

Updated conftest.py Addition

python
import allure
import pytest


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    # Only capture when the test body ("call") fails
    if rep.when == "call" and rep.failed:
        custom_browser = item.funcargs.get("browser")

        if custom_browser is not None and hasattr(custom_browser, "page"):
            page = custom_browser.page

            # 1. Capture screenshot and attach to Allure
            try:
                screenshot = page.screenshot(full_page=True)
                allure.attach(
                    screenshot,
                    name="Screenshot on Failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as e:
                logging.error(f"Failed to capture screenshot on failure: {e}")

            # 2. Capture page source (DOM) and attach to Allure
            try:
                page_source = page.content()
                allure.attach(
                    page_source,
                    name="Page Source (DOM) on Failure",
                    attachment_type=allure.attachment_type.HTML,
                )
            except Exception as e:
                logging.error(f"Failed to capture page source on failure: {e}")

Используйте код с осторожностью.

Why This Works With Your Setup

• custom_browser.page: Accesses the actual Playwright Page object wrapped inside your custom Browser class before the browser fixture's teardown closes it (browser_instance.page.close()).
• Uses your logging setup: Uses logging.error(...) to match the logger configured in your pytest_configure hook.
• rep.when == "call": Ignores setup and teardown failures just as requested.
