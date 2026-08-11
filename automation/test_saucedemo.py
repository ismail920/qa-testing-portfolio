from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def login(page: Page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill(USERNAME)
    page.get_by_placeholder("Password").fill(PASSWORD)
    page.get_by_role("button", name="Login").click()


def test_valid_login(page: Page):
    login(page)
    expect(page).to_have_url(lambda url: "inventory.html" in url)
    expect(page.locator(".title")).to_have_text("Products")


def test_invalid_password(page: Page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Username").fill(USERNAME)
    page.get_by_placeholder("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()
    expect(page.locator('[data-test="error"]')).to_be_visible()


def test_add_product_to_cart(page: Page):
    login(page)
    page.get_by_role("button", name="Add to cart").first.click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


def test_remove_product_from_cart(page: Page):
    login(page)
    page.get_by_role("button", name="Add to cart").first.click()
    page.get_by_role("button", name="Remove").first.click()
    expect(page.locator(".shopping_cart_badge")).to_have_count(0)
