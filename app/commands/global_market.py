from api import CoinGeckoClient
from tabulate import tabulate


def global_feature(vs_currency: str = "usd") -> None:
    """Fetch global crypto market statistics."""
    client = CoinGeckoClient(vs_currency=vs_currency)

    try:
        data = client.global_market().get("data", {})
    except Exception as e:
        print(f"Error: {e}")
        return

    rows = [
        ["Active Cryptocurrencies", data.get("active_cryptocurrencies")],
        ["Markets", data.get("markets")],
        ["Upcoming ICOs", data.get("upcoming_icos")],
        ["Ongoing ICOs", data.get("ongoing_icos")],
        ["Ended ICOs", data.get("ended_icos")],
        ["Total Market Cap (USD)", data.get("total_market_cap", {}).get(vs_currency)],
        ["Total Volume (USD)", data.get("total_volume", {}).get(vs_currency)],
        ["Market Cap Change (24h %)", data.get("market_cap_change_percentage_24h_usd")],
        ["BTC Dominance (%)", data.get("market_cap_percentage", {}).get("btc")],
        ["ETH Dominance (%)", data.get("market_cap_percentage", {}).get("eth")],
    ]

    print(tabulate(rows, tablefmt="fancy_grid"))