import pytest
from playwright.sync_api import Page, expect

@pytest.mark.slow
def test_advanced_navigation_and_tracing(page: Page):
    page.context.tracing.start(screenshots=True, snapshots=True)
    page.goto("https://playwright.dev/")
    expect(page).to_have_title(lambda t: "Playwright" in t)
    page.get_by_role("link", name="Docs").click()
    expect(page.locator("main")).to_contain_text("Guides")
    page.context.tracing.stop(path=f"trace_$TESTNAME.zip")
