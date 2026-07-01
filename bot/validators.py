"""
Input validation utilities for the Binance Futures Trading Bot.

This module validates all user inputs before they are sent
to the Binance API.
"""

import re
from typing import Optional

from bot.exceptions import ValidationError


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> str:
    """
    Validate the trading symbol.

    Rules:
    - Cannot be empty
    - Must be uppercase
    - Must end with USDT
    - Only letters and numbers are allowed

    Args:
        symbol: Trading pair (e.g. BTCUSDT)

    Returns:
        Validated symbol.

    Raises:
        ValidationError: If the symbol is invalid.
    """

    if not symbol:
        raise ValidationError("Trading symbol cannot be empty.")

    symbol = symbol.strip().upper()

    if not symbol.endswith("USDT"):
        raise ValidationError(
            "Trading symbol must end with 'USDT'."
        )

    if not re.fullmatch(r"[A-Z0-9]+", symbol):
        raise ValidationError(
            "Trading symbol contains invalid characters."
        )

    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.

    Args:
        side: BUY or SELL

    Returns:
        Validated side.

    Raises:
        ValidationError: If side is invalid.
    """

    if not side:
        raise ValidationError("Order side is required.")

    side = side.strip().upper()

    if side not in VALID_SIDES:
        raise ValidationError(
            f"Invalid side '{side}'. Allowed values: BUY, SELL."
        )

    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.

    Args:
        order_type: MARKET or LIMIT

    Returns:
        Validated order type.

    Raises:
        ValidationError: If order type is invalid.
    """

    if not order_type:
        raise ValidationError("Order type is required.")

    order_type = order_type.strip().upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            "Invalid order type. Allowed values: MARKET, LIMIT."
        )

    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.

    Args:
        quantity: Order quantity.

    Returns:
        Validated quantity.

    Raises:
        ValidationError: If quantity is invalid.
    """

    try:
        quantity = float(quantity)
    except (ValueError, TypeError):
        raise ValidationError(
            "Quantity must be a valid number."
        )

    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than zero."
        )

    return quantity


def validate_price(
    price: Optional[float],
    order_type: str
) -> Optional[float]:
    """
    Validate order price.

    Price is required only for LIMIT orders.

    Args:
        price: Order price.
        order_type: MARKET or LIMIT.

    Returns:
        Validated price or None.

    Raises:
        ValidationError: If price is invalid.
    """

    order_type = order_type.upper()

    if order_type == "MARKET":
        return None

    if price is None:
        raise ValidationError(
            "Price is required for LIMIT orders."
        )

    try:
        price = float(price)
    except (ValueError, TypeError):
        raise ValidationError(
            "Price must be a valid number."
        )

    if price <= 0:
        raise ValidationError(
            "Price must be greater than zero."
        )

    return price