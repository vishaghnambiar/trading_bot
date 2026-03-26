import hashlib
import hmac
import time
import requests
from urllib.parse import urlencode
from bot.logging_config import setup_logger

BASE_URL = "https://testnet.binancefuture.com"
logger = setup_logger("client")

class BinanceClient:
    def __init__(self, api_key: str, secret_key: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params: dict) -> str:
        query = urlencode(params)
        signature = hmac.new(
            self.secret_key.encode(), query.encode(), hashlib.sha256
        ).hexdigest()
        return signature

    def place_order(self, **params) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        params["signature"] = self._sign(params)

        url = f"{BASE_URL}/fapi/v1/order"
        logger.debug(f"POST {url} | params: {params}")

        try:
            response = self.session.post(url, params=params, timeout=10)
            data = response.json()
            logger.debug(f"Response: {data}")

            if response.status_code != 200:
                logger.error(f"API Error: {data}")
            return data

        except requests.exceptions.ConnectionError:
            logger.error("Network failure — could not connect to Binance Testnet")
            raise
        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            raise