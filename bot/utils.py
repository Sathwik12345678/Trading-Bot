"""
Utility functions for the Binance Futures Trading Bot.
"""

from typing import Any, Dict


def extract_order_summary(response: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract only the important order details from the Binance response.

    Args:
        response: Raw Binance API response.

    Returns:
        Dictionary containing only the required fields.
    """

    return {
        "orderId": response.get("orderId"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
        "status": response.get("status"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice")
        or response.get("avgFillPrice")
        or "N/A",
    }


def print_order_summary(summary: Dict[str, Any]) -> None:
    """
    Print a clean order summary.
    """

    print("\n" + "=" * 50)
    print("ORDER RESPONSE")
    print("=" * 50)

    print(f"Order ID      : {summary['orderId']}")
    print(f"Symbol        : {summary['symbol']}")
    print(f"Side          : {summary['side']}")
    print(f"Order Type    : {summary['type']}")
    print(f"Status        : {summary['status']}")
    print(f"Executed Qty  : {summary['executedQty']}")
    print(f"Average Price : {summary['avgPrice']}")

    print("=" * 50)


def print_success(message: str) -> None:
    """
    Print success message.
    """

    print(f"\n✅ {message}")


def print_error(message: str) -> None:
    """
    Print error message.
    """

    print(f"\n❌ {message}")