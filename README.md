import json
import urllib.request

BASE = "https://data-api.binance.vision/api/v3"

def get_klines(symbol="BTCUSDT"):
    url = f"{BASE}/klines?symbol={symbol}&interval=15m&limit=100"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "CryptoJarvis/1.0"}
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read())

def ema(values, period):
    multiplier = 2 / (period + 1)
    result = values[0]

    for value in values[1:]:
        result = (value * multiplier) + (
            result * (1 - multiplier)
        )

    return result

def analyze(symbol):
    candles = get_klines(symbol)
    closes = [float(candle[4]) for candle in candles]

    fast = ema(closes[-50:], 20)
    slow = ema(closes[-50:], 50)
    price = closes[-1]

    if fast > slow and price > fast:
        signal = "UPTREND"
    elif fast < slow and price < fast:
        signal = "DOWNTREND"
    else:
        signal = "SIDEWAYS"

    return {
        "symbol": symbol,
        "price": price,
        "ema20": round(fast, 4),
        "ema50": round(slow, 4),
        "signal": signal
    }

if __name__ == "__main__":
    for coin in ["BTCUSDT", "ETHUSDT", "SOLUSDT"]:
        try:
            print(json.dumps(analyze(coin), indent=2))
        except Exception as error:
            print(coin, "ERROR:", error)
