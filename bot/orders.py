from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger("orders")

def place_order(client: BinanceClient, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"  # Good Till Cancelled

    logger.info(f"Placing order: {params}")
    response = client.place_order(**params)
    return response