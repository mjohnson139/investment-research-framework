#!/usr/bin/env python3
"""
Stock Research Helper - ETF and Stock Analysis
Research tool for evaluating stocks and ETFs for Roth IRA investment
"""

import sys
import json
import yaml
import yfinance as yf
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import os


class StockResearchHelper:
    """Helper for researching stocks and ETFs"""

    # Cache configuration
    _cache = {}
    _cache_timestamps = {}
    _config = None

    @classmethod
    def load_config(cls, config_path: str = "config.yaml") -> dict:
        """Load configuration from YAML file"""
        if cls._config is None:
            try:
                # Try to load from current directory
                if os.path.exists(config_path):
                    with open(config_path, 'r') as f:
                        cls._config = yaml.safe_load(f)
                # Try to load from script directory
                elif os.path.exists(os.path.join(os.path.dirname(__file__), config_path)):
                    config_path = os.path.join(os.path.dirname(__file__), config_path)
                    with open(config_path, 'r') as f:
                        cls._config = yaml.safe_load(f)
                else:
                    # Return default config if file doesn't exist
                    cls._config = {
                        "cache": {"enabled": True, "ttl_seconds": 300},
                        "api": {"max_workers": 10, "timeout_seconds": 10}
                    }
            except Exception as e:
                print(f"Warning: Could not load config: {e}, using defaults", file=sys.stderr)
                cls._config = {
                    "cache": {"enabled": True, "ttl_seconds": 300},
                    "api": {"max_workers": 10, "timeout_seconds": 10}
                }
        return cls._config

    @classmethod
    def get_cached_data(cls, symbol: str) -> Optional[dict]:
        """Get cached stock data if available and not expired"""
        config = cls.load_config()
        if not config.get("cache", {}).get("enabled", True):
            return None

        ttl = config.get("cache", {}).get("ttl_seconds", 300)

        if symbol in cls._cache:
            cache_time = cls._cache_timestamps.get(symbol, 0)
            if time.time() - cache_time < ttl:
                return cls._cache[symbol]
        return None

    @classmethod
    def set_cached_data(cls, symbol: str, data: dict):
        """Cache stock data with timestamp"""
        config = cls.load_config()
        if config.get("cache", {}).get("enabled", True):
            cls._cache[symbol] = data
            cls._cache_timestamps[symbol] = time.time()

    @classmethod
    def get_stock_data(cls, symbol: str, use_cache: bool = True) -> dict:
        """Get comprehensive data for a stock or ETF"""
        # Check cache first
        if use_cache:
            cached = cls.get_cached_data(symbol.upper())
            if cached is not None:
                return cached

        try:
            ticker = yf.Ticker(symbol.upper())
            info = ticker.info
            hist = ticker.history(period="1y")

            # Calculate metrics
            current_price = info.get('currentPrice', info.get('regularMarketPrice', 0))
            fifty_two_week_high = info.get('fiftyTwoWeekHigh', 0)
            fifty_two_week_low = info.get('fiftyTwoWeekLow', 0)

            # Calculate 1-year return
            one_year_ago = hist.iloc[0]['Close'] if len(hist) > 0 else current_price
            one_year_return = ((current_price - one_year_ago) / one_year_ago * 100) if one_year_ago > 0 else 0

            result = {
                "symbol": symbol.upper(),
                "name": info.get('longName', info.get('shortName', 'N/A')),
                "sector": info.get('sector', 'N/A'),
                "industry": info.get('industry', 'N/A'),
                "current_price": float(current_price),
                "market_cap": info.get('marketCap', 0),
                "dividend_yield": info.get('dividendYield', 0),
                "pe_ratio": info.get('trailingPE', None),
                "pb_ratio": info.get('priceToBook', None),
                "expense_ratio": info.get('expenseRatio', None),  # For ETFs
                "52_week_high": fifty_two_week_high,
                "52_week_low": fifty_two_week_low,
                "52_week_change_pct": ((current_price - fifty_two_week_low) / (fifty_two_week_high - fifty_two_week_low) * 100) if (fifty_two_week_high - fifty_two_week_low) > 0 else 0,
                "1_year_return_pct": one_year_return,
                "description": info.get('longBusinessSummary', 'N/A'),
                "success": True
            }

            # Cache the result
            if use_cache:
                cls.set_cached_data(symbol.upper(), result)

            return result
        except Exception as e:
            return {
                "symbol": symbol.upper(),
                "error": str(e),
                "success": False
            }

    @classmethod
    def compare_stocks(cls, symbols: List[str], parallel: bool = True) -> dict:
        """Compare multiple stocks/ETFs with optional parallel fetching"""
        results = []

        if parallel:
            # Parallel fetching using ThreadPoolExecutor
            config = cls.load_config()
            max_workers = config.get("api", {}).get("max_workers", 10)

            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                # Submit all tasks
                future_to_symbol = {executor.submit(cls.get_stock_data, symbol): symbol for symbol in symbols}

                # Collect results as they complete
                for future in as_completed(future_to_symbol):
                    data = future.result()
                    if data.get('success'):
                        results.append({
                            "symbol": data['symbol'],
                            "name": data['name'],
                            "price": data['current_price'],
                            "1yr_return": round(data['1_year_return_pct'], 2),
                            "pe_ratio": round(data['pe_ratio'], 2) if data['pe_ratio'] else None,
                            "dividend_yield": round(data['dividend_yield'] * 100, 2) if data['dividend_yield'] else 0,
                            "expense_ratio": round(data['expense_ratio'] * 100, 2) if data['expense_ratio'] else None,
                        })
        else:
            # Sequential fetching (original behavior)
            for symbol in symbols:
                data = cls.get_stock_data(symbol)
                if data.get('success'):
                    results.append({
                        "symbol": data['symbol'],
                        "name": data['name'],
                        "price": data['current_price'],
                        "1yr_return": round(data['1_year_return_pct'], 2),
                        "pe_ratio": round(data['pe_ratio'], 2) if data['pe_ratio'] else None,
                        "dividend_yield": round(data['dividend_yield'] * 100, 2) if data['dividend_yield'] else 0,
                        "expense_ratio": round(data['expense_ratio'] * 100, 2) if data['expense_ratio'] else None,
                    })

        return {
            "comparison": results,
            "count": len(results),
            "success": True
        }

    @classmethod
    def analyze_btc_etfs(cls) -> dict:
        """Analyze major BTC ETF options for investment"""
        config = cls.load_config()
        etfs = config.get("btc_etfs", {
            "IBIT": "iShares Bitcoin ETF",
            "FBTC": "Fidelity Bitcoin ETF",
            "GBTC": "Grayscale Bitcoin",
            "BITO": "ProShares Bitcoin Futures",
        })

        results = []

        # Use parallel fetching
        max_workers = config.get("api", {}).get("max_workers", 10)
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_symbol = {executor.submit(cls.get_stock_data, symbol): (symbol, name) for symbol, name in etfs.items()}

            for future in as_completed(future_to_symbol):
                symbol, name = future_to_symbol[future]
                data = future.result()
                if data.get('success'):
                    results.append({
                        "symbol": data['symbol'],
                        "name": name,
                        "price": data['current_price'],
                        "expense_ratio": data['expense_ratio'],
                        "1yr_return": round(data['1_year_return_pct'], 2),
                        "market_cap": data['market_cap'],
                    })

        return {
            "etfs": results,
            "recommendation": "Compare expense ratios and 1-year performance",
            "success": True
        }

    @classmethod
    def analyze_eth_etfs(cls) -> dict:
        """Analyze major ETH ETF options for investment"""
        config = cls.load_config()
        etfs = config.get("eth_etfs", {
            "ETHE": "Grayscale Ethereum Trust",
            "FETH": "Fidelity Ethereum Fund",
        })

        results = []

        # Use parallel fetching
        max_workers = config.get("api", {}).get("max_workers", 10)
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_symbol = {executor.submit(cls.get_stock_data, symbol): (symbol, name) for symbol, name in etfs.items()}

            for future in as_completed(future_to_symbol):
                symbol, name = future_to_symbol[future]
                data = future.result()
                if data.get('success'):
                    results.append({
                        "symbol": data['symbol'],
                        "name": name,
                        "price": data['current_price'],
                        "expense_ratio": data['expense_ratio'],
                        "1yr_return": round(data['1_year_return_pct'], 2),
                        "market_cap": data['market_cap'],
                    })

        return {
            "etfs": results,
            "success": True
        }

    @classmethod
    def analyze_btc_proxy_plays(cls) -> dict:
        """Analyze BTC proxy/treasury plays like MSTR"""
        config = cls.load_config()
        plays = config.get("btc_proxies", {
            "MSTR": "MicroStrategy (BTC Treasury)",
            "BLOK": "Blockchain ETF (Diversified)",
            "COIN": "Coinbase (Crypto Exchange)",
        })

        results = []

        # Use parallel fetching
        max_workers = config.get("api", {}).get("max_workers", 10)
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_symbol = {executor.submit(cls.get_stock_data, symbol): (symbol, description) for symbol, description in plays.items()}

            for future in as_completed(future_to_symbol):
                symbol, description = future_to_symbol[future]
                data = future.result()
                if data.get('success'):
                    results.append({
                        "symbol": data['symbol'],
                        "description": description,
                        "price": data['current_price'],
                        "1yr_return": round(data['1_year_return_pct'], 2),
                        "pe_ratio": data['pe_ratio'],
                        "market_cap": data['market_cap'],
                    })

        return {
            "plays": results,
            "note": "MSTR has highest correlation to BTC; COIN/BLOK more diversified but lower beta",
            "success": True
        }

    @classmethod
    def portfolio_analysis(cls, holdings: Dict[str, int], parallel: bool = True) -> dict:
        """Analyze current portfolio holdings with optional parallel fetching"""
        results = []
        total_value = 0

        if parallel:
            # Parallel fetching
            config = cls.load_config()
            max_workers = config.get("api", {}).get("max_workers", 10)

            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                future_to_holding = {executor.submit(cls.get_stock_data, symbol): (symbol, quantity) for symbol, quantity in holdings.items()}

                for future in as_completed(future_to_holding):
                    symbol, quantity = future_to_holding[future]
                    data = future.result()
                    if data.get('success'):
                        current_value = data['current_price'] * quantity
                        results.append({
                            "symbol": symbol,
                            "name": data['name'],
                            "quantity": quantity,
                            "price": data['current_price'],
                            "value": round(current_value, 2),
                            "1yr_return": round(data['1_year_return_pct'], 2),
                        })
                        total_value += current_value
        else:
            # Sequential fetching
            for symbol, quantity in holdings.items():
                data = cls.get_stock_data(symbol)
                if data.get('success'):
                    current_value = data['current_price'] * quantity
                    results.append({
                        "symbol": symbol,
                        "name": data['name'],
                        "quantity": quantity,
                        "price": data['current_price'],
                        "value": round(current_value, 2),
                        "1yr_return": round(data['1_year_return_pct'], 2),
                    })
                    total_value += current_value

        return {
            "holdings": results,
            "total_value": round(total_value, 2),
            "success": True
        }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: stock_research_helper.py <command> [args]"}))
        sys.exit(1)

    command = sys.argv[1]

    if command == "stock_data":
        symbol = sys.argv[2] if len(sys.argv) > 2 else "GBTC"
        result = StockResearchHelper.get_stock_data(symbol)
        print(json.dumps(result))

    elif command == "compare":
        symbols = sys.argv[2:] if len(sys.argv) > 2 else ["IBIT", "FBTC", "GBTC"]
        result = StockResearchHelper.compare_stocks(symbols)
        print(json.dumps(result))

    elif command == "btc_etfs":
        result = StockResearchHelper.analyze_btc_etfs()
        print(json.dumps(result))

    elif command == "eth_etfs":
        result = StockResearchHelper.analyze_eth_etfs()
        print(json.dumps(result))

    elif command == "btc_proxies":
        result = StockResearchHelper.analyze_btc_proxy_plays()
        print(json.dumps(result))

    elif command == "portfolio":
        # Example: AAPL 100 BLOK 50 COIN 4 MARA 25
        holdings = {}
        for i in range(2, len(sys.argv), 2):
            if i + 1 < len(sys.argv):
                holdings[sys.argv[i]] = int(sys.argv[i + 1])
        result = StockResearchHelper.portfolio_analysis(holdings)
        print(json.dumps(result))

    else:
        print(json.dumps({"error": f"Unknown command: {command}"}))
        sys.exit(1)
