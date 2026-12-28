from dataclasses import dataclass


@dataclass
class Signal:
    symbol: str
    action: str
    price: float
    stop_loss: float
    take_profit: float
    risk_percent: float
    reason: str


def calculate_ema(values, period):
    if len(values) < period:
        return None

    multiplier = 2 / (period + 1)
    result = sum(values[:period]) / period

    for value in values[period:]:
        result = (value - result) * multiplier + result

    return result


def analyze_market(symbol, candles):
    if len(candles) < 60:
        return Signal(
            symbol, "WAIT", 0, 0, 0, 0,
            "Недостаточно данных"
        )

    closes = [float(candle[4]) for candle in candles[:-1]]

    fast_ema = calculate_ema(closes, 20)
    slow_ema = calculate_ema(closes, 50)
    price = closes[-1]

    if fast_ema > slow_ema:
        action = "BUY"
        stop_loss = price * 0.99
        take_profit = price * 1.02
        reason = "Быстрая EMA выше медленной"
    elif fast_ema < slow_ema:
        action = "SELL"
        stop_loss = price * 1.01
        take_profit = price * 0.98
        reason = "Быстрая EMA ниже медленной"
    else:
        action = "WAIT"
        stop_loss = 0
        take_profit = 0
        reason = "Нет чёткого сигнала"

    return Signal(
        symbol,
        action,
        price,
        stop_loss,
        take_profit,
        1.0,
        reason
    )


if __name__ == "__main__":
    print("JARVIS MAX: торговый модуль загружен")
