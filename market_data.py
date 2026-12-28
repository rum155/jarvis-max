import json
import urllib.request

BASE_URL = "https://data-api.binance.vision/api/v3"

def get_price(symbol):
    url = f"{BASE_URL}/ticker/price?symbol={symbol}"

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode())
            return float(data["price"])
    except Exception as error:
        print(f"Ошибка: {error}")
        return None

if __name__ == "__main__":
    for symbol in ["BTCUSDT", "ETHUSDT", "SOLUSDT"]:
        print(symbol, get_price(symbol))
