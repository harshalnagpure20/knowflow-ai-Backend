
# BaseSettings reads configuration values from environment variables.
# This allows us to change settings without modifying our Python code.
from pydantic_settings import BaseSettings, SettingsConfigDict


# Create one central class to manage all application settings.
class Settings(BaseSettings):

    # Name of our application.
    app_name: str = "KnowFlow AI"

    # Current environment: development, testing, or production.
    app_env: str = "development"

    # Enables detailed debugging during development.
    # We should disable this in production.
    app_debug: bool = True

    # All version 1 API endpoints will start with this prefix.
    # Example: /api/v1/health
    api_v1_prefix: str = "/api/v1"

    # PostgreSQL connection URL.
    # We don't provide a default value because the application
    # must have a valid database connection to start.
    database_url: str

    # Configure how Pydantic reads our settings.
    model_config = SettingsConfigDict(
        case_sensitive=False,  # APP_NAME and app_name are treated equally.
        extra="ignore",         # Ignore environment variables we don't use.
    )


# Create one settings object that the rest of the application can import.
# Example: from app.core.config import settings
settings = Settings()
