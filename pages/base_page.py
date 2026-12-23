"""Shared Playwright page-object helpers."""

from playwright.sync_api import Locator, Page


class BasePage:
    """Common navigation and locator actions for page objects."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def navigate(self, url: str) -> None:
        """Navigate to an absolute URL."""
        self.page.goto(url, wait_until="domcontentloaded")

    def wait(self, locator: Locator, state: str = "visible") -> None:
        """Wait for a locator to reach the requested state."""
        locator.wait_for(state=state)

    def click(self, locator: Locator, force: bool = False) -> None:
        """Click a locator using Playwright's auto-waiting."""
        locator.click(force=force)

    def get_text(self, locator: Locator) -> str:
        """Return the visible text of a locator."""
        return locator.inner_text()
