import argparse
import sys
from bot.orders import place_order
from bot.validators import validate_side, validate_type, validate_price
from bot.logging_config import get_logger

logger = get_logger()


def main():
    parser = argparse.ArgumentParser(
        description="Trading Bot CLI - Place orders on Binance Futures"
    )
    
    parser.add_argument(
        "symbol",
        type=str,
        help="Trading pair symbol (e.g., BTCUSDT)"
    )
    
    parser.add_argument(
        "--side",
        type=str,
        required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )
    
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type: MARKET or LIMIT"
    )
    
    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity"
    )
    
    parser.add_argument(
        "--price",
        type=float,
        default=None,
        help="Order price (required for LIMIT orders)"
    )
    
    args = parser.parse_args()
    
    try:
        # Validate inputs
        validate_side(args.side)
        validate_type(args.type)
        validate_price(args.type, args.price)
        
        # Place order
        logger.info(f"Placing {args.type} {args.side} order for {args.quantity} {args.symbol}")
        if args.price:
            logger.info(f"Price: {args.price}")
        
        order = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        logger.info(f"Order placed successfully: {order}")
        print(f"✓ Order placed successfully!")
        print(f"Order ID: {order.get('orderId')}")
        
    except ValueError as ve:
        logger.error(f"Validation error: {ve}")
        print(f"❌ Validation error: {ve}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error placing order: {e}")
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
