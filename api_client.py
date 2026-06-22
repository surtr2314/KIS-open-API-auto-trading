import time
import requests
from typing import Dict, Any, Optional
from logger import get_logger

logger = get_logger("api_client")

class APIClient:
    def __init__(self, token: str, app_key: str, app_secret: str, base_url: str):
        self.token = token
        self.app_key = app_key
        self.app_secret = app_secret
        self.base_url = base_url
        self.logger = logger

    def _get_base_headers(self, tr_id: str) -> Dict[str, str]:
        return {
            "Content-Type": "application/json",
            "authorization": f"Bearer {self.token}",
            "appkey": self.app_key,
            "appsecret": self.app_secret,
            "tr_id": tr_id
        }

    def request(self, method: str, endpoint: str, tr_id: str, params: Optional[Dict] = None, data: Optional[Dict] = None) -> Dict[str, Any]:
        # 모의투자 API 과부하 방지를 위한 보수적 딜레이
        time.sleep(0.5) 
        
        url = f"{self.base_url}{endpoint}"
        headers = self._get_base_headers(tr_id)
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, params=params, timeout=10)
            else:
                response = requests.post(url, headers=headers, json=data, timeout=10)
                
            response.raise_for_status()
            res_json = response.json()
            
            if res_json.get("rt_cd") != "0":
                logger.warning(f"API API Error [{tr_id}]: {res_json.get('msg1')}")
                
            return res_json
        
        except requests.exceptions.RequestException as e:
            logger.error(f"HTTP Request failed: {e}")
            return {}