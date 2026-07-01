"""
Binance Futures Testnet client.

This module is responsible for:
- Creating the Binance client
- Authenticating with Binance Futures Testnet
- Verifying the API connection
"""

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.config import config
from bot.exceptions import BinanceClientError
from bot.logging_config import get_logger

logger = get_logger(__name__)


class BinanceClient:
    """
    Wrapper around the Binance Python SDK.
    """

    def __init__(self) -> None:
        """
        Initialize Binance Futures Testnet client.
        """

        try:
            logger.info("Initializing Binance Futures Testnet client.")

            self.client = Client(
                api_key=config.api_key,
                api_secret=config.api_secret,
                testnet=True
            )

            logger.info("Binance client initialized successfully.")

        except Exception as exc:
            logger.exception("Failed to initialize Binance client.")
            raise BinanceClientError(
                "Unable to initialize Binance client."
            ) from exc

    def test_connection(self) -> bool:
        """
        Verify Binance API connectivity.

        Returns:
            True if the API connection succeeds.

        Raises:
            BinanceClientError
        """

        try:
            logger.info("Testing Binance Futures API connection.")

            self.client.futures_ping()

            logger.info("Connection successful.")

            return True

        except BinanceAPIException as exc:
            logger.exception("Binance API error.")
            raise BinanceClientError(exc.message) from exc

        except BinanceRequestException as exc:
            logger.exception("Network request failed.")
            raise BinanceClientError(str(exc)) from exc

        except Exception as exc:
            logger.exception("Unexpected error.")
            raise BinanceClientError(str(exc)) from exc

    def get_client(self) -> Client:
        """
        Return the underlying Binance client.
        """

        return self.client