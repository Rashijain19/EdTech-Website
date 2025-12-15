import pytest
from utils.browser import Browser

@pytest.fixture(scope='session')
def browser():
    b = Browser()
    yield b
    b.quit()
