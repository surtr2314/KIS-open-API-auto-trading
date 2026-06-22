from api_client import APIClient
from config import TR_ID_PRICE

def get_current_price(client: APIClient, symbol: str) -> int:
    endpoint = "/uapi/domestic-stock/v1/quotations/inquire-price"
    params = {
        "FID_COND_MRKT_DIV_CODE": "J",
        "FID_INPUT_ISCD": symbol
    }
    
    res = client.request("GET", endpoint, TR_ID_PRICE, params=params)
    try:
        price = int(res["output"]["stck_prpr"])
        return price
    except (KeyError, TypeError, ValueError):
        client.logger.error("Failed to parse current price.")
        return 0