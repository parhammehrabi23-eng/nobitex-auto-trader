
import json
import urllib.request
from datetime import datetime

URL = "https://apiv2.nobitex.ir/v3/orderbook/BTCIRT"

def check_market():
    try:
        req = urllib.request.Request(
            URL,
            headers={"User-Agent": "NobitexBot/1.0"}
        )

        with urllib.request.urlopen(req, timeout=15) as response:
            data = json.loads(response.read())

        if data.get("status") != "ok":
            print("Market data unavailable")
            return

        price = float(data["lastTradePrice"])
        bid = float(data["bids"][0][0])
        ask = float(data["asks"][0][0])

        print("NOBITEX TRADING BOT")
        print(datetime.now())
        print("BTC last price:", price)
        print("Best buy:", bid)
        print("Best sell:", ask)
        print("Status: Connected")
        print("Mode: DEMO - No real trades")

    except Exception as error:
        print("Connection error:", error)

if __name__ == "__main__":
    check_market()
