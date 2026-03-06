from bot.client import BinanceClient
from bot.logging_config import logger

def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """Places a market order via the client."""
    client = BinanceClient()
    return client.place_order(
        symbol=symbol,
        side=side,
        order_type="MARKET",
        quantity=quantity
    )

def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    """Places a limit order via the client."""
    client = BinanceClient()
    return client.place_order(
        symbol=symbol,
        side=side,
        order_type="LIMIT",
        quantity=quantity,
        price=price
    )
