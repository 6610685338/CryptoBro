from api import CoinGeckoClient
from tabulate import tabulate
from typing import List


def compare_feature(coin_ids: List[str], vs_currency: str = "usd") -> None:
    """Compare two cryptocurrencies by price and market cap."""
    if len(coin_ids) != 2:
        print(
            "error: compare requires exactly two coins (example: compare bitcoin ethereum)"
        )
        return

    coin1, coin2 = coin_ids

    client = CoinGeckoClient(vs_currency=vs_currency)

    try:
        left = client.coin_market(coin1)
        right = client.coin_market(coin2)
    except Exception as e:
        print(f"Error: {e}")
        return

    headers = ["Metric", left.get("id"), right.get("id")]

    rows = [
        ["Name", left.get("name"), right.get("name")],
        ["Symbol", left.get("symbol"), right.get("symbol")],
        [
            f"Price ({vs_currency})",
            left.get("current_price"),
            right.get("current_price"),
        ],
        [
            "24h Change (%)",
            left.get("price_change_percentage_24h"),
            right.get("price_change_percentage_24h"),
        ],
        [
            f"Market Cap ({vs_currency})",
            left.get("market_cap"),
            right.get("market_cap"),
        ],
        ["Rank", left.get("market_cap_rank"), right.get("market_cap_rank")],
    ]

    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))
