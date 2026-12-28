
from market_data import get_price
from strategy import analyze_market
from paper_trading import (
    load_account,
    show_account,
    save_account,
    open_trade,
    update_trades
)

COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]


def run_jarvis():
    print("=" * 40)
    print("CRYPTO JARVIS MAX")
    print("VIRTUAL TRADING")
    print("=" * 40)

    account = load_account()
    account.setdefault("history", [])

    prices = {}

    for symbol in COINS:
        print("\nАнализ:", symbol)

        price = get_price(symbol)
        signal = analyze_market(symbol)

        if price is None:
            print("Нет данных")
            continue

        prices[symbol] = price

        print("Цена:", price)
        print("Сигнал:", signal["signal"])
        print("Причина:", signal["reason"])

    # Проверяем уже открытые позиции
    update_trades(account, prices)

    # Открываем новые виртуальные позиции
    for symbol in COINS:
        if symbol not in prices:
            continue

        signal = analyze_market(symbol)

        if signal["signal"] in ("BUY", "SELL"):
            open_trade(
                account,
                symbol,
                signal["signal"],
                signal["price"],
                signal["stop_loss"],
                signal["take_profit"]
            )

    save_account(account)
    show_account(account)

    print("\nРеальные сделки не открывались.")


if __name__ == "__main__":
    run_jarvis()
