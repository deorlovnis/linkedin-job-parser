import logging
from contextlib import contextmanager
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService

from app.config import settings

# Configure logger
logger = logging.getLogger(__name__)

# --- Browser-Specific Option Builders ---

def get_firefox_options() -> FirefoxOptions:
    """Configures Firefox options based on settings."""
    options = FirefoxOptions()
    if settings.SELENIUM_HEADLESS:
        options.add_argument("-headless")
    options.add_argument(f"--width={settings.SELENIUM_WINDOW_WIDTH}")
    options.add_argument(f"--height={settings.SELENIUM_WINDOW_HEIGHT}")

    # Anti-detection measures for Firefox
    options.set_preference("dom.webdriver.enabled", False)
    options.set_preference('useAutomationExtension', False)
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0"
    options.set_preference("general.useragent.override", user_agent)

    return options

@contextmanager
def get_webdriver():
    """
    A configurable factory to create and safely tear down a local Selenium WebDriver.

    Yields:
        webdriver.Firefox: The initialized and configured WebDriver instance.
    """
    driver = None

    try:
        browser = settings.SELENIUM_BROWSER.lower()
        if browser != "firefox":
            raise ValueError(f"Unsupported browser configured: '{browser}'. Only 'firefox' is supported for local runs.")

        logger.info("Initializing local Firefox WebDriver")
        options = get_firefox_options()

        # Configure service if a custom geckodriver path is provided
        service = None
        if settings.GECKODRIVER_PATH:
            service = FirefoxService(executable_path=settings.GECKODRIVER_PATH)

        driver = webdriver.Firefox(options=options, service=service) if service else webdriver.Firefox(options=options)
        driver.implicitly_wait(settings.SELENIUM_IMPLICIT_WAIT)

        logger.info("Successfully established local Firefox WebDriver session.")
        yield driver

    except Exception as e:
        logger.error(f"Failed to initialize or use WebDriver: {e}")
        raise

    finally:
        if driver:
            logger.info("Quitting WebDriver session.")
            driver.quit()