"""Regression test. Run with pytest and pytest-playwright."""
from pathlib import Path

def test_search_and_reset(page):
    page.set_content(Path(__file__).with_name("index.html").read_text(encoding="utf-8"))
    page.locator("input").fill("kia")
    assert page.locator("article").count() == 1
    page.locator("select").select_option("30")
    page.locator("#reset").click()
    assert page.locator("select").input_value() == "1"
