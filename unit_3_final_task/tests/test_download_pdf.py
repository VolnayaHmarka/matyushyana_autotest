from pathlib import Path
from typing import Dict

import pytest

from configs.settings import WIKIPEDIA_URL
from framework.ui.browser.browser import Browser
from framework.utils import file_utils
from framework.utils.config_parser import get_config_value
from pages.wikipedia_pages.wikipedia_main_page import WikipediaMainPage
from pages.wikipedia_pages.article_page import ArticlePage
from pages.wikipedia_pages.download_as_pdf_page import DownloadAsPdfPage

SEARCH_REQUEST_TEXT = 'Albert Einstein'

class TestDownloadPdf:

    @pytest.mark.download_pdf
    @pytest.mark.usefixtures("cleanup_download_dir")
    def test_download_pdf(self, browser: Browser, download_dir: Path, test_config: Dict[str, str]):
        search_query = get_config_value(test_config, "download_pdf_search_query", required=True)

        browser.open_url(WIKIPEDIA_URL)

        main_page = WikipediaMainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        main_page.search(search_query)

        article_page = ArticlePage(browser.page)
        article_page.wait_for_page_to_load()
        assert article_page.is_page_open() is True

        article_page.open_download_as_pdf()

        download_as_pdf_page = DownloadAsPdfPage(browser.page)
        download_as_pdf_page.wait_for_page_to_load()
        assert download_as_pdf_page.is_page_open() is True

        expected_file_name = download_as_pdf_page.get_file_name()
        download_file_path = download_as_pdf_page.download_file(download_dir)

        assert download_file_path.name == expected_file_name, f"Downloaded file name '{download_file_path.name}' differs from expected '{expected_file_name}'"
        assert file_utils.is_file_exist(download_file_path), f"File '{download_file_path}' was not downloaded"
