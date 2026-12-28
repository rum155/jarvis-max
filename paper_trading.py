import json
import os

START_BALANCE = 10000.0
RISK_PERCENT = 1.0

STATE_FILE = "paper_account.json"


def load_account():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as file:
            return json.load(file)

    return {
        "balance": START_BALANCE,
        "trades": []
    }


def save_account(account):
    with open(STATE_FILE, "w") as file:
        json.dump(account, file, indent=4)


def open_trade(account, symbol, entry, stop_loss, take_profit):
    risk_amount = account["balance"] * RISK_PERCENT / 100
    distance = abs(entry - stop_loss)

    if distance <= 0:
        print("Ошибка: неверный стоп-лосс")
        return

    quantity = risk_amount / distance

    trade = {
        "symbol": symbol,
        "entry": entry,
        "stop_loss": stop_loss,
        "take_profit": take_profit,
        "quantity": quantity,
        "status": "OPEN"
    }

    account["trades"].append(trade)
    save_account(account)

    print("Виртуальная сделка открыта:", trade)


def show_account(account):
    print("Баланс:", account["balance"], "USDT")
    print("Количество сделок:", len(account["trades"]))


if __name__ == "__main__":
    account = load_account()
    show_account(account)
    save_account(account)
