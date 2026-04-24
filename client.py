from binance.client import Client

API_KEY = "your_api_key"
API_SECRET = "your_secret_key"

def get_client():
    client = Client(API_KEY, API_SECRET, testnet=True)
    return client