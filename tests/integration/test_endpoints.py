# Integration Tests

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_frontend_loads(browser):
    browser.get("http://localhost:3000")
    assert "SaaS Technical Architecture" in browser.page_source

def test_api_health_endpoint(browser):
    browser.get("http://localhost:8000/health")
    assert browser.page_source