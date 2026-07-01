"""
Application configuration.

Loads environment variables from the .env file and validates
that all required configuration values are present.
"""

from dataclasses import dataclass
from os import getenv

from dotenv import load_dotenv

from bot.exceptions import ConfigurationError

# Load variables from .env
load_dotenv()


@dataclass(frozen=True)
class Config:
    """
    Immutable application configuration.
    """

    api_key: str
    api_secret: str
    base_url: str


def load_config() -> Config:
    """
    Load and validate configuration.

    Returns:
        Config: Application configuration.

    Raises:
        ConfigurationError: If required environment variables
        are missing.
    """

    api_key = getenv("BINANCE_API_KEY")
    api_secret = getenv("BINANCE_API_SECRET")
    base_url = getenv("BINANCE_BASE_URL")

    missing = []

    if not api_key:
        missing.append("BINANCE_API_KEY")

    if not api_secret:
        missing.append("BINANCE_API_SECRET")

    if not base_url:
        missing.append("BINANCE_BASE_URL")

    if missing:
        raise ConfigurationError(
            "Missing environment variable(s): "
            + ", ".join(missing)
        )

    return Config(
        api_key=api_key,
        api_secret=api_secret,
        base_url=base_url,
    )


# Global configuration instance
config = load_config()