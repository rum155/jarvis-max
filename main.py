from market_data import get_price
from strategy import analyze_market
from paper_trading import load_account, show_account, save_account


COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]


def run_jarvis():
    print("=" * 40)
    print("       CRYPTO JARVIS MAX")
    print("       VIRTUAL TRADING")
    print("=" * 40)

    account = load_account()
    show_account(account)

    for symbol in COINS:
        print("\nАнализ:", symbol)

        price = get_price(symbol)
        signal = analyze_market(symbol)

        if price is None:
            print("Нет данных о цене")
            continue

        print("Текущая цена:", price)
        print("Сигнал:", signal["signal"])
        print("Причина:", signal["reason"])

        if signal["signal"] in ("BUY", "SELL"):
            print("Стоп-лосс:", signal["stop_loss"])
            print("Тейк-профит:", signal["take_profit"])

    save_account(account)

    print("\nАнализ завершён.")
    print("Реальные сделки не открывались.")


if __name__ == "__main__":
    run_jarvis()
