"""
Custom exception classes for the Binance Futures Trading Bot.

Using custom exceptions makes error handling more readable,
maintainable, and consistent across the application.
"""


class TradingBotError(Exception):
    """Base exception for all trading bot errors."""


class ConfigurationError(TradingBotError):
    """Raised when application configuration is invalid."""


class ValidationError(TradingBotError):
    """Raised when user input validation fails."""


class BinanceClientError(TradingBotError):
    """Raised when communication with Binance fails."""


class OrderPlacementError(TradingBotError):
    """Raised when an order cannot be placed."""