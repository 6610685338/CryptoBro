from api import CoinGeckoClient
from typing import Any
from tabulate import tabulate


def price_feature(coin_id: str, vs_currency: str = "usd") -> None:
    client = CoinGeckoClient(vs_currency=vs_currency)
    try:
        data = client.coin_market(coin_id)
    except Exception as e:
        print(f"Error: {e}")
        return

    rows = [
        ["ID", data.get("id")],
        ["Name", data.get("name")],
        ["Symbol", data.get("symbol")],
        [f"Current price ({vs_currency})", data.get("current_price")],
        [f"24h change (%)", data.get("price_change_percentage_24h")],
        [f"Market cap ({vs_currency})", data.get("market_cap")],
        ["Last updated", data.get("last_updated")],
    ]
    print(tabulate(rows, tablefmt="fancy_grid"))
