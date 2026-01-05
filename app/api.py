from typing import List, Dict, Any, Optional
import requests

BASE = "https://api.coingecko.com/api/v3"


class CoinGeckoClient:
    def __init__(self, vs_currency: str = "usd", timeout: int = 10):
        self.vs_currency = vs_currency
        self.session = requests.Session()
        self.timeout = timeout
        self.headers = {"Accept": "application/json", "User-Agent": "coincli/1.0"}

    def _get(
        self, path: str, params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        url = BASE + path
        try:
            r = self.session.get(
                url, params=params or {}, headers=self.headers, timeout=self.timeout
            )
            r.raise_for_status()
            return r.json()
        except requests.RequestException as e:
            raise RuntimeError(f"CoinGecko API request failed: {e}")

    def top_coins(self, per_page: int = 50, page: int = 1) -> List[Dict[str, Any]]:
        """
        Returns market data for top coins by market cap.
        """
        params = {
            "vs_currency": self.vs_currency,
            "order": "market_cap_desc",
            "per_page": per_page,
            "page": page,
            "sparkline": "false",
            "price_change_percentage": "24h",
        }
        return self._get("/coins/markets", params=params)

    def coin_market(self, coin_id: str) -> Dict[str, Any]:
        """
        Returns market data for a single coin (market endpoint).
        """
        params = {
            "vs_currency": self.vs_currency,
            "ids": coin_id,
            "sparkline": "false",
            "price_change_percentage": "24h",
        }
        data = self._get("/coins/markets", params=params)
        if not data:
            raise ValueError(f"Coin '{coin_id}' not found")
        return data[0]

    def trending(self) -> List[Dict[str, Any]]:
        """
        Returns trending search coins (CoinGecko /search/trending).
        """
        data = self._get("/search/trending")
        # data structure includes 'coins' list, each item has 'item' dict
        items = [c.get("item", {}) for c in data.get("coins", [])]
        return items

    def global_market(self) -> Dict[str, Any]:
        """
        Returns global cryptocurrency data.
        """
        return self._get("/global")
