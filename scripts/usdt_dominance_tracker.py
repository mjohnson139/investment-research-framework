#!/usr/bin/env python3
"""
USDT Dominance Tracker
Logs USDT dominance over time to track capital flows in/out of crypto

Usage:
    python3 usdt_dominance_tracker.py log      # Log current dominance
    python3 usdt_dominance_tracker.py show     # Show history
    python3 usdt_dominance_tracker.py analyze  # Analyze flows
"""

import json
import os
import sys
from datetime import datetime
from coinbase_helper import CoinGeckoHelper

TRACKER_FILE = "usdt_dominance_log.json"

def log_dominance():
    """Log current USDT dominance"""
    data = CoinGeckoHelper.get_dominance()

    if not data.get('success'):
        print(json.dumps({"error": "Failed to get dominance data"}))
        return

    entry = {
        "timestamp": datetime.now().isoformat(),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "usdt_dominance": round(data['dominance']['usdt'], 4),
        "btc_dominance": round(data['dominance']['btc'], 4),
        "eth_dominance": round(data['dominance']['eth'], 4),
        "usdc_dominance": round(data['dominance']['usdc'], 4),
        "total_market_cap": data['total_market_cap_usd'],
        "market_cap_change_24h_pct": data['market_cap_change_24h_pct']
    }

    # Load existing log
    if os.path.exists(TRACKER_FILE):
        with open(TRACKER_FILE, 'r') as f:
            log = json.load(f)
    else:
        log = {"entries": []}

    # Add new entry
    log['entries'].append(entry)

    # Save log
    with open(TRACKER_FILE, 'w') as f:
        json.dump(log, f, indent=2)

    print(json.dumps({
        "message": "Logged USDT dominance",
        "entry": entry,
        "total_entries": len(log['entries'])
    }, indent=2))

def show_history():
    """Show dominance history"""
    if not os.path.exists(TRACKER_FILE):
        print(json.dumps({"error": "No history found. Run 'log' first."}))
        return

    with open(TRACKER_FILE, 'r') as f:
        log = json.load(f)

    print(json.dumps(log, indent=2))

def analyze_flows():
    """Analyze capital flows based on USDT dominance changes"""
    if not os.path.exists(TRACKER_FILE):
        print(json.dumps({"error": "No history found. Run 'log' first."}))
        return

    with open(TRACKER_FILE, 'r') as f:
        log = json.load(f)

    entries = log['entries']

    if len(entries) < 2:
        print(json.dumps({"error": "Need at least 2 data points to analyze"}))
        return

    latest = entries[-1]
    previous = entries[-2]
    first = entries[0]

    # Latest vs Previous
    usdt_change = latest['usdt_dominance'] - previous['usdt_dominance']
    usdt_change_pct = (usdt_change / previous['usdt_dominance']) * 100

    # Since first entry
    usdt_change_total = latest['usdt_dominance'] - first['usdt_dominance']
    usdt_change_pct_total = (usdt_change_total / first['usdt_dominance']) * 100

    # Determine flow
    if usdt_change > 0:
        flow = "OUT of crypto → INTO stablecoins (BEARISH/RISK-OFF)"
    else:
        flow = "OUT of stablecoins → INTO crypto (BULLISH/RISK-ON)"

    analysis = {
        "latest_reading": {
            "date": latest['date'],
            "usdt_dominance": f"{latest['usdt_dominance']}%",
            "btc_dominance": f"{latest['btc_dominance']}%",
            "total_market_cap": f"${latest['total_market_cap']:,.0f}"
        },
        "change_since_previous": {
            "previous_date": previous['date'],
            "usdt_dominance_change": f"{usdt_change:+.4f}%",
            "usdt_dominance_change_pct": f"{usdt_change_pct:+.2f}%",
            "interpretation": flow
        },
        "change_since_first": {
            "first_date": first['date'],
            "usdt_dominance_change": f"{usdt_change_total:+.4f}%",
            "usdt_dominance_change_pct": f"{usdt_change_pct_total:+.2f}%"
        },
        "total_data_points": len(entries)
    }

    print(json.dumps(analysis, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: usdt_dominance_tracker.py [log|show|analyze]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "log":
        log_dominance()
    elif command == "show":
        show_history()
    elif command == "analyze":
        analyze_flows()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
