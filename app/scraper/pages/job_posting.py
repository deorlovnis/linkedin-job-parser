import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

logger = logging.getLogger(__name__)

class JobPostingPage(BasePage):
    """
    Page Object representing a single LinkedIn job posting page.
    """
    # locators
    TITLE_LOCATOR = (By.CLASS_NAME, 'top-card-layout__title')
    COMPANY_NAME_LOCATOR = (By.CLASS_NAME, 'topcard__org-name-link')
    LOCATION_LOCATOR = (By.CLASS_NAME, 'topcard__flavor--bullet')
    DESCRIPTION_CONTAINER_LOCATOR = (By.CLASS_NAME, "show-more-less-html")
    SHOW_MORE_BUTTON_LOCATOR = (By.CLASS_NAME, "show-more-less-html__button")
    CRITERIA_LIST_LOCATOR = (By.CLASS_NAME, 'description__job-criteria-item')
    CRITERIA_HEADER_LOCATOR = (By.CLASS_NAME, 'description__job-criteria-subheader')
    CRITERIA_TEXT_LOCATOR = (By.CLASS_NAME, 'description__job-criteria-text')

    def load(self):
        """
        Loads the job posting URL and handles any initial pop-ups.
        This overrides the base load method to add custom actions.
        """
        super().load()
        # Dismiss potential sign-in or message pop-ups
        self.send_escape_key()

    def _expand_job_description(self):
        """Finds and clicks the 'Show more' button if it exists."""
        logger.info("Attempting to expand job description.")
        try:
            button = WebDriverWait(self.driver, 2).until(
                EC.presence_of_element_located(self.SHOW_MORE_BUTTON_LOCATOR)
            )
            button.click()
            logger.info("'Show more' button clicked.")
        except TimeoutException:
            logger.info("'Show more' button not found, description may already be expanded.")

    def get_job_title(self) -> str:
        return self.get_text(self.TITLE_LOCATOR).strip()

    def get_company_name(self) -> str:
        return self.get_text(self.COMPANY_NAME_LOCATOR).strip()
        
    def get_location(self) -> str:
        return self.get_text(self.LOCATION_LOCATOR).strip()

    def get_job_description(self) -> str:
        self._expand_job_description()
        description_container = self.find_element(self.DESCRIPTION_CONTAINER_LOCATOR)
        return description_container.text.strip() if description_container else ""

    def _get_criteria(self) -> dict:
        """Helper to parse the 'Job Criteria' section into a dictionary."""
        criteria_dict = {}
        criteria_elements = self.find_elements(self.CRITERIA_LIST_LOCATOR)
        for element in criteria_elements:
            try:
                # Find sub-elements relative to the criteria item
                header = element.find_element(*self.CRITERIA_HEADER_LOCATOR).text.strip()
                value = element.find_element(*self.CRITERIA_TEXT_LOCATOR).text.strip()
                # Normalize the key
                normalized_key = header.lower().replace(' ', '_')
                criteria_dict[normalized_key] = value
            except Exception:
                logger.warning("Could not parse a criteria element.", exc_info=True)
        return criteria_dict

    def get_seniority_level(self) -> str | None:
        """Extracts Seniority Level from the criteria list."""
        return self._get_criteria().get('seniority_level')

    def get_employment_type(self) -> str | None:
        """Extracts Employment Type from the criteria list."""
        return self._get_criteria().get('employment_type')