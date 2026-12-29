
import pytest
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com"
PW = "secret_sauce"


def login(page: Page, user: str, pw: str):
    page.goto(URL)
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill(pw)
    page.get_by_role("button", name="Login").click()


def expect_products(page: Page):
    expect(page.get_by_role("img", name="Sauce Labs").first).to_be_visible(timeout=15000)


def open_menu(page: Page):
    page.locator("#react-burger-menu-btn").click()


def open_catalog(page: Page, link_id: str):
    open_menu(page)
    page.locator("#dynamic_catalog_sidebar_link").click()
    page.locator(link_id).click()
    expect_products(page)


def check_about(page: Page):
    open_menu(page)
    page.locator("#about_sidebar_link").click()
    page.wait_for_url("**/saucelabs.com**", wait_until="load", timeout=30000)
    expect(page.get_by_role("heading").first).to_be_visible(timeout=15000)
    page.wait_for_timeout(2000)
    page.goto(URL + "/inventory.html")
    expect_products(page)


def logout(page: Page):
    open_menu(page)
    page.locator("#logout_sidebar_link").click()
    expect(page).to_have_url(URL + "/")


def test_login_success(page: Page):
    login(page, "standard_user", PW)
    expect(page).to_have_url(URL + "/inventory.html")

    for link_id in [
        "#dynamic_catalog_lazy_load_link",
        "#dynamic_catalog_spinner_link",
        "#dynamic_catalog_slider_link",
    ]:
        open_catalog(page, link_id)

    check_about(page)
    logout(page)


@pytest.mark.parametrize("user, pw, message", [
    ("locked_out_user", PW, "locked out"),
    ("standard_user", "wrong", "do not match"),
    ("", PW, "Username is required"),
    ("standard_user", "", "Password is required"),
    ("admin", "admin", "do not match"),
    ("", "", "Epic sadface: Username is required"),
])
def test_login_fail(page: Page, user, pw, message):
    login(page, user, pw)
    expect(page.locator('[data-test="error"]')).to_contain_text(message)
    expect(page).to_have_url(URL + "/")