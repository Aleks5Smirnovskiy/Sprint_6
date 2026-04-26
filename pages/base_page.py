from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click_element(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def scroll_to_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        return element

    def scroll_and_click(self, locator, timeout=10):
        element = self.scroll_to_element(locator, timeout)
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator, timeout=10):
        return self.find_element(locator, timeout).text

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_new_tab_and_switch(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.window_handles) > 1
        )
        self.driver.switch_to.window(self.driver.window_handles[1])

    def wait_until_url_is_loaded(self, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.current_url not in ('', 'about:blank')
        )

    def url_contains_any(self, *parts):
        current_url = self.get_current_url()
        return any(part in current_url for part in parts)
