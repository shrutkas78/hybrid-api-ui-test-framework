"""Centralised configuration.

Every value can be overridden without touching code, via a `.env` file
(see .env.example) or real environment variables, e.g.:

    API_BASE_URL=https://staging.example.com pytest -m api
"""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- Web UI under test (Sauce Demo) ------------------------------------
    base_url: str = "https://www.saucedemo.com"
    standard_user: str = "standard_user"
    locked_out_user: str = "locked_out_user"
    ui_password: str = "secret_sauce"  # public demo credentials

    # --- API under test (Restful Booker) -----------------------------------
    api_base_url: str = "https://restful-booker.herokuapp.com"
    api_username: str = "admin"  # public demo credentials
    api_password: str = "password123"

    # --- Timeouts -----------------------------------------------------------
    ui_timeout_ms: int = 10_000  # Playwright works in milliseconds
    api_timeout_s: int = 30      # requests works in seconds


@lru_cache
def get_settings() -> Settings:
    """Cached accessor so the whole run shares one Settings instance."""
    return Settings()
