from api import CoinGeckoClient
from tabulate import tabulate


def trending_feature(vs_currency: str = "usd") -> None:
    """Fetch trending coins from CoinGecko Search Trending."""
    client = CoinGeckoClient(vs_currency=vs_currency)

    try:
        items = client.trending()
    except Exception as e:
        print(f"Error: {e}")
        return

    if not items:
        print("No trending data available.")
        return

    rows = []
    for item in items:
        rows.append([
            item.get("id"),
            item.get("name"),
            item.get("symbol"),
            item.get("market_cap_rank"),
            item.get("score"),
        ])

    headers = ["ID", "Name", "Symbol", "Rank", "Score"]

    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))
