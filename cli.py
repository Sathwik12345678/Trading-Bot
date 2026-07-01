"""
Command Line Interface for the Binance Futures Trading Bot.
"""

import argparse
import sys

from bot.exceptions import OrderPlacementError, ValidationError
from bot.orders import OrderService
from bot.utils import (
    extract_order_summary,
    print_error,
    print_order_summary,
    print_success,
)
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


def create_parser() -> argparse.ArgumentParser:
    """
    Create the command-line argument parser.
    """

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (e.g. BTCUSDT)",
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL",
    )

    parser.add_argument(
        "--type",
        dest="order_type",
        required=True,
        help="MARKET or LIMIT",
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity",
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price (Required for LIMIT orders)",
    )

    return parser


def print_request_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
) -> None:
    """
    Display the order request before sending it.
    """

    print("\n" + "=" * 50)
    print("ORDER REQUEST")
    print("=" * 50)

    print(f"Symbol        : {symbol}")
    print(f"Side          : {side}")
    print(f"Order Type    : {order_type}")
    print(f"Quantity      : {quantity}")

    if order_type == "LIMIT":
        print(f"Price         : {price}")

    print("=" * 50)


def main() -> None:
    """
    Main application entry point.
    """

    parser = create_parser()
    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print_request_summary(
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        service = OrderService()

        response = service.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        summary = extract_order_summary(response)

        print_order_summary(summary)

        print_success("Order placed successfully!")

    except ValidationError as exc:
        print_error(str(exc))
        sys.exit(1)

    except OrderPlacementError as exc:
        print_error(str(exc))
        sys.exit(1)

    except KeyboardInterrupt:
        print_error("Operation cancelled by user.")
        sys.exit(1)

    except Exception as exc:
        print_error(f"Unexpected Error: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()