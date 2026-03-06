import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from bot.logging_config import logger

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, api_key: str = None, api_secret: str = None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API key or secret is missing.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in the environment.")
            
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })
        
    def _generate_signature(self, query_string: str) -> str:
        """Generates HMAC SHA256 signature for private endpoints."""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
    def _request(self, method: str, endpoint: str, params: dict = None) -> dict:
        """Internal method to handle signed requests and error checking."""
        if params is None:
            params = {}
            
        # Add mandatory timestamp for signed endpoints
        params['timestamp'] = int(time.time() * 1000)
        
        # Create query string and sign it
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        
        # Append signature to parameters
        params['signature'] = signature
        
        url = f"{BASE_URL}{endpoint}"
        logger.info(f"Sending {method} request to {url}")
        logger.debug(f"Request payload: {params}")
        
        try:
            if method == "POST":
                # For POST, Binance typically expects form data or query params for order placement
                # We'll use params to build the URL cleanly which is standard for Binance API
                response = self.session.post(url, params=params)
            elif method == "GET":
                response = self.session.get(url, params=params)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
                
            # Log response details
            logger.info(f"Received response status: {response.status_code}")
            
            # Raise an HTTPError if the HTTP request returned an unsuccessful status code
            response.raise_for_status()
            
            data = response.json()
            logger.debug(f"API Response: {data}")
            return data
            
        except requests.exceptions.HTTPError as errh:
            logger.error(f"HTTP Error: {errh}")
            try:
                # Try to extract the Binance specific error message
                error_data = response.json()
                logger.error(f"Binance API Error: {error_data.get('msg', 'Unknown Error')} (Code: {error_data.get('code', 'Unknown')})")
                raise Exception(f"Binance API Error: {error_data.get('msg')} (Code: {error_data.get('code')})")
            except ValueError:
                raise Exception(f"HTTP Error: {errh}")
        except requests.exceptions.ConnectionError as errc:
            logger.error(f"Error Connecting: {errc}")
            raise Exception(f"Network Connection Error: {errc}")
        except requests.exceptions.Timeout as errt:
            logger.error(f"Timeout Error: {errt}")
            raise Exception(f"Request Timeout: {errt}")
        except requests.exceptions.RequestException as err:
            logger.error(f"An unexpectedly error occurred: {err}")
            raise Exception(f"Unknown Request Error: {err}")
            
    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
        """Places an order on Binance Futures Testnet."""
        endpoint = "/fapi/v1/order"
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC" # Good Till Cancelled is required for LIMIT orders
            
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}")
        return self._request("POST", endpoint, params)
