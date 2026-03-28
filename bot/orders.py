import random
import time

def place_market_order(symbol, side, quantity):
    try:
        # simulate delay (like real API)
        time.sleep(1)

        order = {
            "orderId": random.randint(10000, 99999),
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": round(random.uniform(50000, 70000), 2)
        }

        return order

    except Exception as e:
        return {"error": str(e)}
def place_limit_order(symbol, side, quantity, price):
    try:
        import random
        import time

        time.sleep(1)

        order = {
            "orderId": random.randint(10000, 99999),
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "status": "NEW",
            "price": price,
            "executedQty": 0,
        }

        return order

    except Exception as e:
        return {"error": str(e)}    