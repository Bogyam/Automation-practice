import re
import pytest
from playwright.sync_api import Page , expect

def test_1(page:Page):

    # tag ( tag # id)
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("input#small-searchterms").fill("t-shirts")
    page.wait_for_timeout(5000)

def test_2(page:Page):

    # tag ( tag.class)

    page.goto("https://demowebshop.tricentis.com/")
    page.locator("input.search-box-text").fill("jackets")
    page.wait_for_timeout(5000)

def test_3(page:Page):

    # tag attribute ([attribute = value])
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("input[value='Search store']").fill("troursers")
    page.wait_for_timeout(5000)

def test_4(page:Page):

    # tag class attribute ( tag.class[attribute=value)
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("input.search-box-text[value='Search store']").fill("bmw")
    page.wait_for_timeout(5000)