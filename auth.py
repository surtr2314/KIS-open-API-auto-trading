import json
import os
import datetime
import requests
from config import BASE_URL, APP_KEY, APP_SECRET
from logger import get_logger

logger = get_logger("auth")
TOKEN_FILE = "token_cache.json"

def get_access_token() -> str:
    today_str = datetime.date.today().isoformat()
    
    # 1. 캐시 확인
    if os.path.exists(TOKEN_FILE):
        try:
            with open(TOKEN_FILE, 'r') as f:
                data = json.load(f)
                if data.get("date") == today_str and data.get("token"):
                    logger.info("Loaded cached token for today.")
                    return data["token"]
        except Exception as e:
            logger.warning(f"Failed to read token cache: {e}")

    # 2. 캐시가 없거나 날짜가 다르면 새로 발급
    logger.info("Requesting new access token...")
    url = f"{BASE_URL}/oauth2/tokenP"
    headers = {"content-type": "application/json"}
    body = {
        "grant_type": "client_credentials",
        "appkey": APP_KEY,
        "appsecret": APP_SECRET
    }
    
    response = requests.post(url, headers=headers, json=body, timeout=10)
    response.raise_for_status()
    
    token = response.json().get("access_token")
    if not token:
        raise ValueError("Token not found in response")

    # 3. 토큰 저장
    with open(TOKEN_FILE, 'w') as f:
        json.dump({"date": today_str, "token": token}, f)
        
    logger.info("New token successfully issued and cached.")
    return token