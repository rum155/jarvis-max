import json
import urllib.request

BASE_URL = "https://data-api.binance.vision/api/v3"


def request_json(endpoint):
    url = BASE_URL + endpoint

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "JARVIS-MAX"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            return json.loads(response.read().decode())

    except Exception as error:
        print(f"Ошибка API: {error}")
        return None


def get_price(symbol):
    data = request_json(f"/ticker/price?symbol={symbol}")

    if data:
        return float(data["price"])

    return None


def get_candles(symbol, interval="1h", limit=100):
    data = request_json(
        f"/klines?symbol={symbol}&interval={interval}&limit={limit}"
    )

    if not data:
        return []

    return data


if __name__ == "__main__":
    for symbol in ["BTCUSDT", "ETHUSDT", "SOLUSDT"]:
        print(symbol, get_price(symbol))
        print("Свечей:", len(get_candles(symbol)))
