import pytest
from playwright.sync_api import Playwright


base_url = "https://restful-booker.herokuapp.com"
@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    context = playwright.request.new_context()
    yield context
    context.dispose()
