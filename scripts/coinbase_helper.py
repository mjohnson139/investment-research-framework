#!/usr/bin/env python3
"""
Coinbase Advanced API Helper + CoinGecko Integration
Simple wrapper around coinbase-advanced-py for investment research
"""

import os
import sys
import json
import requests
from coinbase.rest import RESTClient

# CoinGecko API (no auth needed)
COINGECKO_API_BASE = "https://api.coingecko.com/api/v3"

class CoinbaseHelper:
    def __init__(self):
        api_key = os.getenv('COINBASE_API_KEY')
        api_secret = os.getenv('COINBASE_API_SECRET')

        if not api_key or not api_secret:
            raise ValueError("COINBASE_API_KEY and COINBASE_API_SECRET environment variables required")

        self.client = RESTClient(api_key=api_key, api_secret=api_secret)

    def get_ticker_price(self, ticker: str) -> dict:
        """Get current price for a ticker (e.g., 'BTC-USD', 'ETH-USD')"""
        try:
            product = self.client.get_product(ticker)
            return {
                "ticker": ticker,
                "product_id": product.product_id,
                "price": float(product.price),
                "volume_24h": float(product.volume_24h),
                "price_24h_change_pct": float(product.price_percentage_change_24h),
                "volume_24h_change_pct": float(product.volume_percentage_change_24h),
                "status": product.status,
                "success": True
            }
        except Exception as e:
            return {
                "ticker": ticker,
                "error": str(e),
                "success": False
            }

    def get_account_summary(self) -> dict:
        """Get summary of all accounts"""
        return {
            "note": "Account listing disabled - use get_price for market data",
            "success": False
        }

    def get_multiple_prices(self, tickers: list) -> dict:
        """Get prices for multiple tickers"""
        results = []
        for ticker in tickers:
            results.append(self.get_ticker_price(ticker))
        return {
            "tickers": results,
            "success": all(r.get('success') for r in results)
        }


class CoinGeckoHelper:
    """CoinGecko API helper for market data, dominance, and fundamentals"""

    @staticmethod
    def get_dominance(currency: str = "usd") -> dict:
        """Get market dominance percentages for major cryptocurrencies"""
        try:
            url = f"{COINGECKO_API_BASE}/global"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            dominance = data['data'].get('market_cap_percentage', {})
            return {
                "dominance": {
                    "btc": dominance.get('btc', 0),
                    "eth": dominance.get('eth', 0),
                    "usdt": dominance.get('usdt', 0),
                    "usdc": dominance.get('usdc', 0),
                    "bnb": dominance.get('bnb', 0),
                    "xrp": dominance.get('xrp', 0),
                    "sol": dominance.get('sol', 0),
                    "ada": dominance.get('ada', 0),
                },
                "total_market_cap_usd": data['data']['total_market_cap'].get('usd', 0),
                "market_cap_change_24h_pct": data['data'].get('market_cap_change_percentage_24h_usd', 0),
                "success": True
            }
        except Exception as e:
            return {
                "error": str(e),
                "success": False
            }

    @staticmethod
    def get_coin_data(coin_id: str) -> dict:
        """Get detailed data for a specific coin (e.g., 'tether', 'bitcoin', 'ethereum')"""
        try:
            url = f"{COINGECKO_API_BASE}/coins/{coin_id}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            market_data = data.get('market_data', {})
            return {
                "name": data.get('name'),
                "symbol": data.get('symbol', '').upper(),
                "market_cap_rank": data.get('market_cap_rank'),
                "current_price_usd": market_data.get('current_price', {}).get('usd', 0),
                "market_cap_usd": market_data.get('market_cap', {}).get('usd', 0),
                "volume_24h_usd": market_data.get('total_volume', {}).get('usd', 0),
                "price_change_24h_pct": market_data.get('price_change_percentage_24h', 0),
                "ath_usd": market_data.get('ath', {}).get('usd', 0),
                "atl_usd": market_data.get('atl', {}).get('usd', 0),
                "fully_diluted_valuation_usd": market_data.get('fully_diluted_valuation', {}).get('usd', 0),
                "success": True
            }
        except Exception as e:
            return {
                "coin_id": coin_id,
                "error": str(e),
                "success": False
            }

    @staticmethod
    def get_stablecoin_data() -> dict:
        """Get market data for major stablecoins (USDT dominance)"""
        # For now, just get USDT and USDC via their global dominance percentages
        # Individual coin lookups are rate-limited
        try:
            dominance_data = CoinGeckoHelper.get_dominance()
            if not dominance_data.get('success'):
                raise Exception("Failed to get dominance data")

            # USDT and USDC dominance from global market
            usdt_dominance = dominance_data['dominance'].get('usdt', 0)
            usdc_dominance = dominance_data['dominance'].get('usdc', 0)

            # Total market cap
            total_mcap = dominance_data.get('total_market_cap_usd', 1)

            # Calculate approximate values
            usdt_mcap = (usdt_dominance / 100) * total_mcap
            usdc_mcap = (usdc_dominance / 100) * total_mcap

            # Among stablecoins, USDT dominance
            stablecoin_total = usdt_mcap + usdc_mcap  # Simplified
            usdt_stablecoin_dominance = (usdt_mcap / stablecoin_total * 100) if stablecoin_total > 0 else 0

            return {
                "global_dominance": {
                    "usdt_pct": round(usdt_dominance, 2),
                    "usdc_pct": round(usdc_dominance, 2),
                },
                "usdt_market_cap_usd": round(usdt_mcap, 0),
                "usdc_market_cap_usd": round(usdc_mcap, 0),
                "usdt_dominance_among_stablecoins_pct": round(usdt_stablecoin_dominance, 2),
                "total_market_cap_usd": round(total_mcap, 0),
                "note": "Stablecoin data from global dominance metrics (USDT + USDC only)",
                "success": True
            }
        except Exception as e:
            return {
                "error": str(e),
                "success": False
            }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: coinbase_helper.py <command> [args]"}))
        sys.exit(1)

    command = sys.argv[1]

    # Coinbase commands
    if command == "get_price":
        helper = CoinbaseHelper()
        ticker = sys.argv[2] if len(sys.argv) > 2 else "BTC-USD"
        result = helper.get_ticker_price(ticker)
        print(json.dumps(result))

    elif command == "get_accounts":
        helper = CoinbaseHelper()
        result = helper.get_account_summary()
        print(json.dumps(result))

    elif command == "get_prices":
        helper = CoinbaseHelper()
        tickers = sys.argv[2:] if len(sys.argv) > 2 else ["BTC-USD", "ETH-USD"]
        result = helper.get_multiple_prices(tickers)
        print(json.dumps(result))

    # CoinGecko commands
    elif command == "dominance":
        result = CoinGeckoHelper.get_dominance()
        print(json.dumps(result))

    elif command == "coin_data":
        coin_id = sys.argv[2] if len(sys.argv) > 2 else "bitcoin"
        result = CoinGeckoHelper.get_coin_data(coin_id)
        print(json.dumps(result))

    elif command == "stablecoins":
        result = CoinGeckoHelper.get_stablecoin_data()
        print(json.dumps(result))

    else:
        print(json.dumps({"error": f"Unknown command: {command}"}))
        sys.exit(1)
