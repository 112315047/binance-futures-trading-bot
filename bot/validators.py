def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not symbol.isalnum():
        raise ValueError(f"Invalid symbol format: '{symbol}'. Must be alphanumeric.")
    return symbol

def validate_side(side: str) -> str:
    side = side.strip().upper()
    valid_sides = ["BUY", "SELL"]
    if side not in valid_sides:
        raise ValueError(f"Invalid side: '{side}'. Must be one of {valid_sides}.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    valid_types = ["MARKET", "LIMIT"]
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type: '{order_type}'. Must be one of {valid_types}.")
    return order_type

def validate_quantity(quantity_str: str) -> float:
    try:
        quantity = float(quantity_str)
    except ValueError:
        raise ValueError(f"Invalid quantity: '{quantity_str}'. Must be a valid number.")
    
    if quantity <= 0:
        raise ValueError(f"Invalid quantity: {quantity}. Must be strictly positive.")
    return quantity

def validate_price(price_str: str, order_type: str) -> float:
    if order_type == "MARKET":
        return 0.0  # Not applicable
    
    if not price_str:
        raise ValueError(f"Price is required for {order_type} orders.")
        
    try:
        price = float(price_str)
    except ValueError:
        raise ValueError(f"Invalid price: '{price_str}'. Must be a valid number.")
        
    if price <= 0:
        raise ValueError(f"Invalid price: {price}. Must be strictly positive.")
        
    return price
