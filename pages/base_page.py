from playwright.sync_api import Page  # type: ignore[import]

from utils.logger import get_logger


class BasePage:
    """Common ground for all page objects: the Playwright page + a logger."""

    def __init__(self, page: Page):
        self.page = page
        self.log = get_logger(self.__class__.__name__)
