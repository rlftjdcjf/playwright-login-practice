

import pytest
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com"
PW = "secret_sauce"


def login(page: Page, user: str, pw: str):
    page.goto(URL)
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill(pw)
    page.get_by_role("button", name="Login").click()


def open_catalog(page: Page, link_id: str):
    page.locator("#react-burger-menu-btn").click()
    page.locator("#dynamic_catalog_sidebar_link").click()
    page.locator(link_id).click()


def test_login_success(page: Page):
    login(page, "standard_user", PW)
    expect(page).to_have_url(URL + "/inventory.html")

    for link_id in [
        "#dynamic_catalog_lazy_load_link",
        "#dynamic_catalog_spinner_link",
        "#dynamic_catalog_slider_link",
    ]:
        open_catalog(page, link_id)

    page.locator("#react-burger-menu-btn").click()
    expect(page.locator("#about_sidebar_link")).to_be_visible()
    page.locator("#about_sidebar_link").click()
    
    page.wait_for_url("**/saucelabs.com**", wait_until="domcontentloaded", timeout=10000)
    page.goto(URL + "/inventory.html", wait_until="domcontentloaded")

    expect(page).to_have_url(URL + "/inventory.html")
    expect(page.locator("#inventory_container").first).to_be_visible()

    page.locator("#react-burger-menu-btn").click()
    expect(page.locator("#logout_sidebar_link")).to_be_visible()
    page.locator("#logout_sidebar_link").click()
    expect(page).to_have_url(URL + "/")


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