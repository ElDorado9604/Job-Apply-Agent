import pytest


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": None,
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    existing_args = browser_type_launch_args.get("args", [])
    return {
        **browser_type_launch_args,
        "args": [*existing_args, "--start-maximized"],
    }


@pytest.fixture(scope="function")
def home_page(page):
    from pages.home_page import HomePage
    return HomePage(page)

@pytest.fixture(scope="function")
def login_page(page):
    from pages.login_page import LoginPage
    return LoginPage(page)

@pytest.fixture(scope="session")
def settings():
    from config.settings import Settings
    return Settings
