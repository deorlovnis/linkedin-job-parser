import logging
from app.scraper.driver import get_webdriver
from app.scraper.pages.job_posting import JobPostingPage
from app.api.schemas import Job

logger = logging.getLogger(__name__)

class ParsingException(Exception):
    """Custom exception for parsing-related errors."""
    pass

class JobParsingService:
    """
    Encapsulates the business logic for scraping and parsing a LinkedIn job posting.
    """
    def parse_job_from_url(self, url: str) -> Job:
        """
        Orchestrates the scraping of a single LinkedIn job URL.

        This method manages the WebDriver lifecycle, interacts with the
        Page Object Model to extract data, and returns a structured Job object.

        Args:
            url: The full LinkedIn job posting URL.

        Returns:
            A Pydantic Job model populated with the scraped data.
        
        Raises:
            ParsingException: If any critical information (like title or company)
                              cannot be found or if the page fails to load.
        """
        logger.info(f"Starting to parse job from URL: {url}")
        
        try:
            with get_webdriver() as driver:
                job_page = JobPostingPage(driver=driver, url=url)
                
                job_page.load()
                
                logger.info("Extracting job details...")
                job_title = job_page.get_job_title()
                company_name = job_page.get_company_name()
                

                job_data: dict[str, str | None] = {
                    "job_title": job_title,
                    "job_linkedin_url": url,
                    "job_description": job_page.get_job_description(),
                    "company_name": company_name,
                    "location": job_page.get_location(),
                    "seniority": job_page.get_seniority_level(),
                    "employment_type": job_page.get_employment_type()
                }
                
                logger.info(f"Successfully parsed job: {job_title} at {company_name}")
                
                return Job.model_validate(job_data)

        except Exception as e:
            logger.error(f"An unexpected error occurred while parsing {url}: {e}")
            # Re-raise as a custom exception to be handled by the Celery task
            raise ParsingException(f"Failed to parse job from {url}. Reason: {e}")

parsing_service = JobParsingService()