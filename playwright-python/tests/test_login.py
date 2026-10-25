from playwright.sync_api import Page

def test_valid_login(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    assert "inventory" in page.url
    print("Valid login passed")

def test_invalid_login(page: Page):
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "wrong_user")
    page.fill("#password", "wrong_pass")
    page.click("#login-button")
    error = page.inner_text(".error-message-container")
    assert "Epic sadface" in error
    print("Invalid login passed")
