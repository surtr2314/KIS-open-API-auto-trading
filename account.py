from api_client import APIClient
from config import TR_ID_BALANCE, ACCOUNT_PREFIX, ACCOUNT_SUFFIX

def get_balance_and_holdings(client: APIClient, symbol: str) -> dict:
    endpoint = "/uapi/domestic-stock/v1/trading/inquire-balance"
    params = {
        "CANO": ACCOUNT_PREFIX,
        "ACNT_PRDT_CD": ACCOUNT_SUFFIX,
        "AFHR_FLPR_YN": "N",
        "OFL_YN": "",
        "INQR_DVSN": "02",
        "UNPR_DVSN": "01",
        "FUND_STTL_ICLD_YN": "N",
        "FNCG_AMT_AUTO_RDPT_YN": "N",
        "PRCS_DVSN": "01",
        "CTX_AREA_FK100": "",
        "CTX_AREA_NK100": ""
    }
    
    res = client.request("GET", endpoint, TR_ID_BALANCE, params=params)
    
    holdings = 0
    available_cash = 0
    
    try:
        if "output1" in res:
            for item in res["output1"]:
                if item.get("pdno") == symbol:
                    holdings = int(item.get("hldg_qty", 0))
                    break
        if "output2" in res and len(res["output2"]) > 0:
            available_cash = int(res["output2"][0].get("dnca_tot_amt", 0))
            
        return {"holdings": holdings, "cash": available_cash}
    except Exception as e:
        client.logger.error(f"Failed to parse balance: {e}")
        return {"holdings": 0, "cash": 0}