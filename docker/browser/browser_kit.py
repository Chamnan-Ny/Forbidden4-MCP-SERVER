"""Small Playwright helper for CTF browser scripts."""

from playwright.sync_api import sync_playwright


def launch(headless: bool = True):
    """Start Playwright and Chromium with Docker-safe flags."""
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(
        headless=headless,
        args=["--no-sandbox", "--disable-dev-shm-usage"],
    )
    return playwright, browser


def page_for(browser, viewport=(1440, 1000), user_agent=None):
    context = browser.new_context(
        viewport={"width": viewport[0], "height": viewport[1]},
        user_agent=user_agent,
        ignore_https_errors=True,
    )
    return context.new_page()
