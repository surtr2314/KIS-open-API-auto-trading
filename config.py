import os
from dotenv import load_dotenv

load_dotenv()

# Credentials
ACCOUNT = os.getenv("GH_ACCOUNT")
APP_KEY = os.getenv("GH_APPKEY")
APP_SECRET = os.getenv("GH_APPSECRET")

# System Config
BASE_URL = "https://openapivts.koreainvestment.com:29443"
SYMBOL = "005930"
PRICE_OFFSET = 2000      # 주문 가격 차이
POLLING_INTERVAL = 30    # 메인 루프 대기 시간 (초) - 보수적 접근
ACCOUNT_PREFIX = ACCOUNT[:8] if ACCOUNT else ""
ACCOUNT_SUFFIX = ACCOUNT[8:] if ACCOUNT else ""

# TR_ID Placeholders (모의투자 기준)
TR_ID_PRICE = "FHKST01010100"      # 주식현재가 시세
TR_ID_BALANCE = "VTTC8434R"        # 주식 잔고조회 (모의)
TR_ID_ORDER_BUY = "VTTC0802U"      # 주식 현금매수 (모의)
TR_ID_ORDER_SELL = "VTTC0801U"     # 주식 현금매도 (모의)