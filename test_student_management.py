
import os
import uuid
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# Local Windows URL by default.
# Docker/Jenkins can override it using the BASE_URL environment variable.
BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000")


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    # Headless Chrome is required for automated testing
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    # Docker has Chrome installed inside its container.
    # webdriver-manager downloads a matching ChromeDriver when needed.
    service = Service(ChromeDriverManager().install())

    browser = webdriver.Chrome(
        service=service,
        options=options
    )

    browser.implicitly_wait(5)

    yield browser

    browser.quit()


# TEST 1: Homepage loads successfully
def test_homepage_loads(driver):
    driver.get(BASE_URL)

    assert driver.title


# TEST 2: Homepage contains Student heading
def test_homepage_heading(driver):
    driver.get(BASE_URL)

    assert "Student" in driver.page_source


# TEST 3: Add Student page opens
def test_add_student_page_opens(driver):
    driver.get(BASE_URL + "/students/add")

    assert "Add New Student" in driver.page_source


# TEST 4: Add a student successfully
def test_add_student_successfully(driver):
    driver.get(BASE_URL + "/students/add")

    unique_email = f"selenium_{uuid.uuid4().hex[:8]}@example.com"

    driver.find_element(By.NAME, "name").send_keys("Selenium Ali")
    driver.find_element(By.NAME, "email").send_keys(unique_email)
    driver.find_element(By.NAME, "department").send_keys("Computer Science")
    driver.find_element(By.NAME, "age").send_keys("22")

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(BASE_URL + "/")
    )

    assert "Selenium Ali" in driver.page_source


# TEST 5: Edit Student option exists
def test_edit_student_page_opens(driver):
    driver.get(BASE_URL)

    assert "Edit" in driver.page_source


# TEST 6: Search for a student
def test_search_student(driver):
    driver.get(BASE_URL)

    search = driver.find_element(By.NAME, "search")
    search.send_keys("Selenium Ali")
    search.submit()

    assert "Selenium Ali" in driver.page_source


# TEST 7: Health endpoint works
def test_health_endpoint(driver):
    driver.get(BASE_URL + "/health")

    assert "ok" in driver.page_source


# TEST 8: Name field exists
def test_add_page_contains_name_field(driver):
    driver.get(BASE_URL + "/students/add")

    assert driver.find_element(By.NAME, "name").is_displayed()


# TEST 9: Email field exists
def test_add_page_contains_email_field(driver):
    driver.get(BASE_URL + "/students/add")

    assert driver.find_element(By.NAME, "email").is_displayed()


# TEST 10: Department field exists
def test_add_page_contains_department_field(driver):
    driver.get(BASE_URL + "/students/add")

    assert driver.find_element(By.NAME, "department").is_displayed()


# TEST 11: Age field exists
def test_add_page_contains_age_field(driver):
    driver.get(BASE_URL + "/students/add")

    assert driver.find_element(By.NAME, "age").is_displayed()


# TEST 12: Email field has email input type
def test_student_email_field_type(driver):
    driver.get(BASE_URL + "/students/add")

    email = driver.find_element(By.NAME, "email")

    assert email.get_attribute("type") == "email"


# TEST 13: Age minimum value is 1
def test_student_age_minimum(driver):
    driver.get(BASE_URL + "/students/add")

    age = driver.find_element(By.NAME, "age")

    assert age.get_attribute("min") == "1"


# TEST 14: Age maximum value is 120
def test_student_age_maximum(driver):
    driver.get(BASE_URL + "/students/add")

    age = driver.find_element(By.NAME, "age")

    assert age.get_attribute("max") == "120"


# TEST 15: Search field exists
def test_search_field_exists(driver):
    driver.get(BASE_URL)

    assert driver.find_element(By.NAME, "search").is_displayed()
