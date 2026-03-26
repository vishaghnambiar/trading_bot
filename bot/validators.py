def validate_inputs(symbol, side, order_type, quantity, price):
    errors = []

    if not symbol or not symbol.isalpha():
        errors.append("Symbol must be alphabetic (e.g., BTCUSDT)")

    if side not in ("BUY", "SELL"):
        errors.append("Side must be BUY or SELL")

    if order_type not in ("MARKET", "LIMIT"):
        errors.append("Order type must be MARKET or LIMIT")

    try:
        qty = float(quantity)
        if qty <= 0:
            errors.append("Quantity must be greater than 0")
    except (TypeError, ValueError):
        errors.append("Quantity must be a valid number")

    if order_type == "LIMIT":
        if price is None:
            errors.append("Price is required for LIMIT orders")
        else:
            try:
                p = float(price)
                if p <= 0:
                    errors.append("Price must be greater than 0")
            except (TypeError, ValueError):
                errors.append("Price must be a valid number")

    return errors