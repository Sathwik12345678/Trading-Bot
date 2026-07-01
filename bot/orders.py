"""
Order management for Binance Futures Testnet.

This module is responsible for:
- Placing MARKET and LIMIT orders
- Logging API requests and responses
- Measuring execution time
- Handling Binance API exceptions
"""

import time
from typing import Any, Dict, Optional

from binance.enums import TIME_IN_FORCE_GTC
from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import BinanceClient
from bot.exceptions import OrderPlacementError
from bot.logging_config import get_logger

logger = get_logger(__name__)

SEPARATOR = "=" * 80
SUB_SEPARATOR = "-" * 80


class OrderService:
    """
    Service responsible for placing orders on Binance Futures Testnet.
    """

    def __init__(self) -> None:
        """Initialize Binance Futures client."""
        self.client = BinanceClient().get_client()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Place a MARKET or LIMIT order.

        Args:
            symbol: Trading pair (e.g. BTCUSDT)
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Required for LIMIT orders

        Returns:
            Binance API response.

        Raises:
            OrderPlacementError
        """

        start_time = time.perf_counter()

        try:
            logger.info(SEPARATOR)
            logger.info("ORDER REQUEST")
            logger.info(SEPARATOR)

            logger.info("Symbol         : %s", symbol)
            logger.info("Side           : %s", side)
            logger.info("Order Type     : %s", order_type)
            logger.info("Quantity       : %s", quantity)

            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = TIME_IN_FORCE_GTC

                logger.info("Price          : %s", price)
                logger.info("Time In Force  : %s", TIME_IN_FORCE_GTC)
            else:
                logger.info("Price          : MARKET")

            logger.info(SUB_SEPARATOR)
            logger.info("Submitting order to Binance Futures Testnet...")

            response = self.client.futures_create_order(**params)

            execution_time = time.perf_counter() - start_time

            logger.info(SUB_SEPARATOR)
            logger.info("ORDER RESPONSE")
            logger.info(SUB_SEPARATOR)

            logger.info("Order ID       : %s", response.get("orderId"))
            logger.info("Status         : %s", response.get("status"))
            logger.info("Executed Qty   : %s", response.get("executedQty"))
            logger.info(
                "Average Price  : %s",
                response.get("avgPrice")
                or response.get("avgFillPrice")
                or "N/A",
            )
            logger.info("Execution Time : %.3f seconds", execution_time)

            logger.info(SEPARATOR)

            return response

        except BinanceAPIException as exc:
            execution_time = time.perf_counter() - start_time

            logger.error(SEPARATOR)
            logger.error("BINANCE API ERROR")
            logger.error(SEPARATOR)
            logger.error("Symbol         : %s", symbol)
            logger.error("Side           : %s", side)
            logger.error("Order Type     : %s", order_type)
            logger.error("Error Code     : %s", exc.code)
            logger.error("Error Message  : %s", exc.message)
            logger.error("Execution Time : %.3f seconds", execution_time)
            logger.exception("Full Exception")
            logger.error(SEPARATOR)

            raise OrderPlacementError(exc.message) from exc

        except BinanceRequestException as exc:
            execution_time = time.perf_counter() - start_time

            logger.error(SEPARATOR)
            logger.error("NETWORK ERROR")
            logger.error(SEPARATOR)
            logger.error("Error          : %s", str(exc))
            logger.error("Execution Time : %.3f seconds", execution_time)
            logger.exception("Full Exception")
            logger.error(SEPARATOR)

            raise OrderPlacementError("Network error while placing order.") from exc

        except Exception as exc:
            execution_time = time.perf_counter() - start_time

            logger.error(SEPARATOR)
            logger.error("UNEXPECTED ERROR")
            logger.error(SEPARATOR)
            logger.error("Error          : %s", str(exc))
            logger.error("Execution Time : %.3f seconds", execution_time)
            logger.exception("Full Exception")
            logger.error(SEPARATOR)

            raise OrderPlacementError(
                "Unexpected error occurred while placing order."
            ) from exc