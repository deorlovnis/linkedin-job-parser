import os
from pydantic_settings import BaseSettings
from pydantic import Field, model_validator
from typing import Literal

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Settings(BaseSettings):
    """
    Application configuration settings.
    Values are loaded from environment variables or .env file.
    Defaults are provided as fallbacks.
    """
    
    # Database Configuration
    DATABASE_URL: str = Field(
        default=f"sqlite+aiosqlite:///{os.path.join(BASE_DIR, 'job_parser.db')}",
        description="Database connection URL"
    )
    DATABASE_ECHO: bool = Field(
        default=False,
        description="Enable SQLAlchemy SQL query logging"
    )
    
    # Selenium Configuration (local WebDriver)
    SELENIUM_BROWSER: Literal["firefox"] = Field(
        default="firefox",
        description="Browser to use for scraping (only firefox supported)"
    )
    SELENIUM_HEADLESS: bool = Field(
        default=True,
        description="Run browser in headless mode"
    )
    SELENIUM_WINDOW_WIDTH: int = Field(
        default=1920,
        description="Browser window width in pixels"
    )
    SELENIUM_WINDOW_HEIGHT: int = Field(
        default=1080,
        description="Browser window height in pixels"
    )
    SELENIUM_IMPLICIT_WAIT: int = Field(
        default=5,
        description="Implicit wait timeout in seconds"
    )
    SELENIUM_EXPLICIT_WAIT: int = Field(
        default=5,
        description="Explicit wait timeout in seconds"
    )
    GECKODRIVER_PATH: str | None = Field(
        default=None,
        description="Path to geckodriver executable (None = use PATH)"
    )

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore"
    }


settings = Settings()