import sys
from config import APP_KEY, APP_SECRET, BASE_URL, ACCOUNT
from auth import get_access_token
from api_client import APIClient
from trader import run_trading_loop
from logger import get_logger

logger = get_logger("main")

def main():
    if not all([APP_KEY, APP_SECRET, ACCOUNT]):
        logger.error("Environment variables (GH_ACCOUNT, GH_APPKEY, GH_APPSECRET) are missing in .env file.")
        sys.exit(1)

    try:
        token = get_access_token()
        client = APIClient(token, APP_KEY, APP_SECRET, BASE_URL)
        run_trading_loop(client)
    except Exception as e:
        logger.error(f"Failed to initialize program: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()