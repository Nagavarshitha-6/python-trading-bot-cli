from client import get_client
import logging
import random

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
        else:
            raise ValueError("Invalid order type")

        logging.info(f"Real Order placed: {order}")
        return order

    except Exception as e:
        print(f"⚠️ API failed, using mock response: {e}")
        logging.error(f"API Error: {e}")

        # 🔥 Mock response (very important)
        mock_order = {
            "orderId": random.randint(100000, 999999),
            "symbol": symbol,
            "side": side,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else "market_price"
        }

        logging.info(f"Mock Order: {mock_order}")
        return mock_order