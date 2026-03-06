import argparse
import sys
from dotenv import load_dotenv
from bot.logging_config import logger
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.orders import place_market_order, place_limit_order

def main():
    # Load environment variables
    load_dotenv()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side (BUY or SELL)")
    parser.add_argument("--order_type", required=True, help="Order type (MARKET or LIMIT)")
    parser.add_argument("--quantity", required=True, help="Quantity to trade")
    parser.add_argument("--price", required=False, help="Price (required only for LIMIT orders)", default=None)
    
    args = parser.parse_args()
    
    logger.info("Initializing trade request...")
    
    try:
        # Validate inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        print("\nOrder failed")
        print(f"Error: {e}")
        sys.exit(1)
        
    print("\nOrder Request Summary")
    print("-" * 25)
    print(f"Symbol:      {symbol}")
    print(f"Side:        {side}")
    print(f"Order Type:  {order_type}")
    print(f"Quantity:    {quantity}")
    if order_type == "LIMIT":
        print(f"Price:       {price}")
    print("-" * 25)
    
    try:
        if order_type == "MARKET":
            response = place_market_order(symbol, side, quantity)
        else:
            response = place_limit_order(symbol, side, quantity, price)
            
        print("\nOrder Response")
        print("-" * 25)
        print(f"Order ID:          {response.get('orderId', 'N/A')}")
        print(f"Status:            {response.get('status', 'N/A')}")
        print(f"Executed Quantity: {response.get('executedQty', 'N/A')}")
        
        avg_price = response.get('avgPrice')
        if not avg_price or float(avg_price) == 0.0:
            avg_price = "N/A"
        print(f"Average Price:     {avg_price}")
        print("-" * 25)
        
        print("\nOrder placed successfully\n")
        logger.info(f"Successfully placed {order_type} order {response.get('orderId')} for {symbol}.")
        
    except Exception as e:
        logger.error(f"Order Placement Error: {e}")
        print("\nOrder failed")
        print(f"Error: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
