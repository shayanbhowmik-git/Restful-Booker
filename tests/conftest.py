import pytest
from playwright.sync_api import Playwright
import json

base_url = "https://restful-booker.herokuapp.com"
@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    context = playwright.request.new_context()
    yield context
    context.dispose()

def read_json(file_name):
    with open(file_name) as json_file:
        data = json.load(json_file)
        return data