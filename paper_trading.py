
import json
import os

START_BALANCE = 10000.0
RISK_PERCENT = 1.0
MAX_TRADES = 3
FEE_RATE = 0.001

STATE_FILE = "paper_account.json"


def load_account():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as file:
            account = json.load(file)
            if "balance" in account and "trades" in account:
                return account

    return {
        "balance": START_BALANCE,
        "trades": [],
        "history": []
    }


def save_account(account):
    with open(STATE_FILE, "w") as file:
        json.dump(account, file, indent=4)


def open_trade(account, symbol, signal, price,
               stop_loss, take_profit):

    if signal not in ("BUY", "SELL"):
        return

    if any(t["symbol"] == symbol for t in account["trades"]):
        return

    if len(account["trades"]) >= MAX_TRADES:
        return

    distance = abs(price - stop_loss)

    if distance <= 0 or price <= 0:
        return

    risk_amount = account["balance"] * RISK_PERCENT / 100
    quantity = risk_amount / distance

    # Не используем плечо: ограничиваем общий номинал балансом.
    exposure = sum(
        t["entry"] * t["quantity"]
        for t in account["trades"]
    )

    if exposure + price * quantity > account["balance"]:
        return

    entry_fee = price * quantity * FEE_RATE
    account["balance"] -= entry_fee

    trade = {
        "symbol": symbol,
        "side": signal,
        "entry": price,
        "stop_loss": stop_loss,
        "take_profit": take_profit,
        "quantity": quantity,
        "entry_fee": entry_fee
    }

    account["trades"].append(trade)
    save_account(account)

    print("ВИРТУАЛЬНАЯ СДЕЛКА ОТКРЫТА:", symbol, signal)


def update_trades(account, prices):
    remaining = []

    for trade in account["trades"]:
        symbol = trade["symbol"]
        price = prices.get(symbol)

        if price is None:
            remaining.append(trade)
            continue

        side = trade["side"]
        stop = trade["stop_loss"]
        target = trade["take_profit"]

        if side == "BUY":
            stopped = price <= stop
            targeted = price >= target
            direction = 1
        else:
            stopped = price >= stop
            targeted = price <= target
            direction = -1

        if not stopped and not targeted:
            remaining.append(trade)
            continue

        exit_price = price
        gross_pnl = (
            (exit_price - trade["entry"])
            * trade["quantity"]
            * direction
        )

        exit_fee = exit_price * trade["quantity"] * FEE_RATE
        net_pnl = gross_pnl - exit_fee

        account["balance"] += net_pnl

        account["history"].append({
            "symbol": symbol,
            "side": side,
            "entry": trade["entry"],
            "exit": exit_price,
            "net_pnl": net_pnl,
            "result": "WIN" if net_pnl > 0 else "LOSS"
        })

        reason = "STOP LOSS" if stopped else "TAKE PROFIT"
        print("СДЕЛКА ЗАКРЫТА:", symbol, reason)
        print("Результат:", round(net_pnl, 2), "USDT")

    account["trades"] = remaining
    save_account(account)


def show_account(account):
    print("\n===== JARVIS PAPER ACCOUNT =====")
    print("Баланс:", round(account["balance"], 2), "USDT")
    print("Открытых сделок:", len(account["trades"]))
    print("Закрытых сделок:", len(account["history"]))


if __name__ == "__main__":
    account = load_account()
    show_account(account)
