from playwright.sync_api import Page, Locator
from loguru import logger

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        logger.info(f"Navigating to {url}")
        self.page.goto(url)

    def click_element(self, selector: str):
        logger.info(f"Clicking element: {selector}")
        self.page.locator(selector).click()

    def fill_input(self, selector: str, value: str):
        logger.info(f"Filling input {selector} with value")
        self.page.locator(selector).fill(value)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).text_content()

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()
