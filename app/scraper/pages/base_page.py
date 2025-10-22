import logging
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from app.config import settings

logger = logging.getLogger(__name__)

class BasePage:
    """
    The foundation for all page objects. Contains common Selenium actions.
    """
    def __init__(self, driver: WebDriver, url: str = ''):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, settings.SELENIUM_EXPLICIT_WAIT)

    def load(self):
        """Navigates to the page's URL."""
        logger.info(f'Loading page with URL: {self.url}')
        self.driver.get(self.url)

    def find_element(self, locator: tuple) -> WebElement | None:
        """Finds a single web element, returns None if not found."""
        try:
            return self.driver.find_element(*locator)
        except NoSuchElementException:
            logger.warning(f'Element with locator {locator} not found.')
            return None

    def find_elements(self, locator: tuple) -> list[WebElement]:
        """Finds all web elements matching the locator, returns empty list if none."""
        return list(self.driver.find_elements(*locator))

    def wait_for_element(self, locator: tuple) -> WebElement | None:
        """Waits for an element to be present on the page, returns None on timeout."""
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            logger.warning(f'Timed out waiting for element with locator {locator}.')
            return None
            
    def click(self, locator: tuple):
        """Waits for an element and clicks it."""
        element = self.wait_for_element(locator)
        if element:
            element.click()

    def get_text(self, locator: tuple) -> str:
        """Finds an element and returns its text, returns empty string if not found."""
        element = self.find_element(locator)
        return element.text if element else ''
        
    def send_escape_key(self):
        """Sends an ESCAPE key press to the browser, useful for closing modals."""
        logger.info('Sending ESCAPE key.')
        ActionChains(self.driver).send_keys(Keys.ESCAPE).perform()