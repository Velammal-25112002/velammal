import os
from datetime import datetime
import pytest
from pages.login_page import LoginPage
from data.test_data import data


# ------------------------
# Pytest HTML Report Config
# ------------------------
def pytest_configure(config):
    """Configure pytest HTML report path with timestamp."""
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"reports/report_{now}.html"
    config.option.self_contained_html = True


# ------------------------
# Browser Fixture
# ------------------------
@pytest.fixture(scope="function", params=["chrome", "edge", "firefox"])
def browserInvoke(playwright, request):
    """
    Launch a fresh browser per test for stability.
    Supports Chrome, Edge, Firefox.
    """
    browser_name = request.param

    if browser_name == "chrome":
        browser = playwright.chromium.launch(channel="chrome", headless=False)
    elif browser_name == "edge":
        browser = playwright.chromium.launch(channel="msedge", headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    context = browser.new_context()
    page = context.new_page()
    page.set_default_navigation_timeout(60000)

    yield page

    try:
        context.close()
        browser.close()
        print(f"[INFO] Browser '{browser_name}' closed successfully.")
    except Exception as e:
        print(f"[ERROR] Closing browser '{browser_name}': {e}")


# ------------------------
# Login Fixture
# ------------------------
@pytest.fixture(scope="function")
def orangehrm_session_cookie(browserInvoke):
    """
    Login via UI and return OrangeHRM session cookie.
    """
    login_page = LoginPage(browserInvoke, data)
    login_page.navigate()

    print("[INFO] Starting login process for OrangeHRM.")
    try:
        cookie = login_page.login()
        print("[INFO] Login successful, session cookie retrieved.")
        return cookie
    except Exception as e:
        browserInvoke.screenshot(path="reports/login_error.png")
        print(f"[ERROR] Login failed: {e}")
        raise


# ------------------------
# API Request Fixture
# ------------------------
@pytest.fixture
def api_request(playwright):
    """
    Provide Playwright API request context.
    """
    request_context = playwright.request.new_context()
    print("[INFO] API request context created.")

    yield request_context

    try:
        request_context.dispose()
        print("[INFO] API request context disposed.")
    except Exception as e:
        print(f"[ERROR] Failed to dispose API request context: {e}")


# ------------------------
# Hooks
# ------------------------
def pytest_runtest_setup(item):
    print(f"[HOOK] Setting up test: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    print(f"[HOOK] Tearing down test: {item.name}")


def pytest_runtest_logreport(report):
    if report.failed:
        print(f"[HOOK] Test FAILED: {report.nodeid}")
    elif report.passed:
        print(f"[HOOK] Test PASSED: {report.nodeid}")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot on test failure (call phase only).
    """
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("browserInvoke")

        # API-only tests will not have a page
        if not page:
            return

        try:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_path = f"screenshots/{item.name}_{timestamp}.png"
            page.screenshot(path=screenshot_path, full_page=True)
            print(f"[INFO] Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"[ERROR] Failed to capture screenshot: {e}")
