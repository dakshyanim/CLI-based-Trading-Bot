import argparse
from bot.orders import place_market_order, place_limit_order

import logging
from bot.logging_config import setup_logger

def parse_arguments():
    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    return parser.parse_args()


def print_summary(args):
    print(" Order Summary:")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")

    if args.type == "LIMIT":
        print(f"Price: {args.price}")


def execute_order(args):
    if args.type == "MARKET":
        return place_market_order(args.symbol, args.side, args.quantity)

    if args.type == "LIMIT":
        if args.price is None:
            raise ValueError("Price is required for LIMIT orders")
        return place_limit_order(args.symbol, args.side, args.quantity, args.price)


def print_response(result):
    print(" Order Response:")

    if "error" in result:
        print(" Failed:", result["error"])
        return

    print(f"Order ID: {result['orderId']}")
    print(f"Status: {result['status']}")
    print(f"Executed Qty: {result.get('executedQty')}")

    if "avgPrice" in result:
        print(f"Avg Price: {result['avgPrice']}")

    if "price" in result:
        print(f"Limit Price: {result['price']}")

    print("Order placed successfully")

def main():
    setup_logger()

    import logging
    logging.info("Logger started")

    try:
        args = parse_arguments()
        logging.info(f"Request: {args}")

        print_summary(args)

        result = execute_order(args)
        logging.info(f"Response: {result}")

        print_response(result)

    except Exception as e:
        logging.error(f"Error: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    main()        