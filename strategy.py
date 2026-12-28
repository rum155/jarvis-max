from market_data import get_candles


def calculate_ema(values, period):
    if len(values) < period:
        return None

    multiplier = 2 / (period + 1)
    result = sum(values[:period]) / period

    for value in values[period:]:
        result = (value - result) * multiplier + result

    return result


def analyze_market(symbol):
    candles = get_candles(symbol, interval="1h", limit=100)

    if len(candles) < 60:
        return {"symbol": symbol, "signal": "WAIT",
                "reason": "Недостаточно данных"}

    # Последняя свеча ещё формируется, поэтому исключаем её.
    closes = [float(candle[4]) for candle in candles[:-1]]

    fast = calculate_ema(closes, 20)
    slow = calculate_ema(closes, 50)
    price = closes[-1]

    if fast > slow:
        signal = "BUY"
        stop_loss = price * 0.99
        take_profit = price * 1.02
        reason = "EMA 20 выше EMA 50"

    elif fast < slow:
        signal = "SELL"
        stop_loss = price * 1.01
        take_profit = price * 0.98
        reason = "EMA 20 ниже EMA 50"

    else:
        signal = "WAIT"
        stop_loss = None
        take_profit = None
        reason = "Нет сигнала"

    return {
        "symbol": symbol,
        "price": price,
        "signal": signal,
        "stop_loss": stop_loss,
        "take_profit": take_profit,
        "reason": reason
    }


if __name__ == "__main__":
    for coin in ["BTCUSDT", "ETHUSDT", "SOLUSDT"]:
        print(analyze_market(coin))
