import pytest
from playwright.sync_api import sync_playwright
from utils.config import config_loader
from utils.defects import DefectManager

@pytest.fixture(scope="session")
def config():
    return config_loader.load_config()

@pytest.fixture(scope="session")
def browser_context(config):
    with sync_playwright() as p:
        browser = p[config.browser].launch(headless=config.headless)
        context = browser.new_context()
        yield context
        browser.close()

@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        # Example: Log defect to Jira if test fails
        DefectManager.log_defect(item.name, str(call.excinfo))
