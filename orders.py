from api_client import APIClient
from config import TR_ID_ORDER_BUY, TR_ID_ORDER_SELL, ACCOUNT_PREFIX, ACCOUNT_SUFFIX

def place_order(client: APIClient, symbol: str, price: int, qty: int, order_type: str) -> bool:
    """order_type: 'BUY' or 'SELL'"""
    endpoint = "/uapi/domestic-stock/v1/trading/order-cash"
    tr_id = TR_ID_ORDER_BUY if order_type == "BUY" else TR_ID_ORDER_SELL
    
    data = {
        "CANO": ACCOUNT_PREFIX,
        "ACNT_PRDT_CD": ACCOUNT_SUFFIX,
        "PDNO": symbol,
        "ORD_DVSN": "00", # 00: 지정가
        "ORD_QTY": str(qty),
        "ORD_UNPR": str(price)
    }
    
    client.logger.info(f"Requesting {order_type} order for {symbol}: {qty} shares @ {price} KRW")
    res = client.request("POST", endpoint, tr_id, data=data)
    
    if res.get("rt_cd") == "0":
        client.logger.info(f"{order_type} order accepted. Order No: {res.get('output', {}).get('ODNO', 'Unknown')}")
        return True
    return False