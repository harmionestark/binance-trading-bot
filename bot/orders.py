def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        # comment real API call if needed
        
        order = {
            "orderId": 123456,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else "market_price"
        }

        return order

    except Exception as e:
        raise