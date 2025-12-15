from selenium.webdriver.common import by
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains

DEFAULT_TIMEOUT = 30
LONG_DEFAULT_TIMEOUT = 60
SHORT_DEFAULT_TIMEOUT = 15
TWO_SECOND_TIMEOUT = 2

class Browser:
    def __init__(self):
        self.driver  = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()


    def get(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        by, value = locator
        return self.driver.find_element(by, value)

    def find_elements(self, locator):
        by, value = locator
        return self.driver.find_elements(by, value)

    def find_elements_and_click(self, locator):
        by, value = locator
        self.driver.find_elements(by, value).click()

    def find_element_and_click(self, locator):
        by, value = locator
        self.driver.find_element(by, value).click()

    def wait_for_element_is_clickable(self, locator):
        by, value = locator
        return WebDriverWait(self.driver, SHORT_DEFAULT_TIMEOUT).until(EC.element_to_be_clickable((by, value)))

    def wait_for_element_and_displayed(self, locator):
        by, value = locator
        return WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(EC.visibility_of_element_located((by, value)))

    def quit(self):
        self.driver.quit()

    def type(self, locator):
        by, value = locator
        self.wait_for_element_and_displayed(locator)
        element = self.driver.find_element(locator)
        element.send_keys(value)

    def switch_to_new_window(self):
        new_window_location = len (self.driver.window_handles) -1
        new_window = self.driver.window_handles[new_window_location]
        self.driver.switch_to.window(new_window)

    def switch_back_to_first_window(self):
        self.driver.switch_to.window(self.driver.window_handles[0])

    def page_scroll_down(self, xaxis, yaxis):
        command = "window.scrollBy({}, {})".format(xaxis, yaxis)
        self.driver.execute_script(command)

    def not_visible_click(self, locator):
        by, value = locator
        element = self.driver.find_element(by, value)
        self.driver.execute_script("arguments[0].click();", element)

    def click_missed(self, locator):
        self.mouse_hover(locator)
        self.not_visible_click(locator)

    def mouse_hover(self, locator):
        action = ActionChains(self.driver)
        element = self.find_element(locator)
        action.move_to_element(element)
        action.perform()


    # def enter(self):






