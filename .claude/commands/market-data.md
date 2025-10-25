# Quick Market Data Reference

One-liner commands to get crypto market intelligence for research.

## Activate Venv (First)
```bash
source venv/bin/activate
```

## Live Prices (Coinbase)

**Single ticker:**
```bash
python3 coinbase_helper.py get_price BTC-USD
```

**Multiple tickers:**
```bash
python3 coinbase_helper.py get_prices BTC-USD ETH-USD XRP-USD USDC-USD
```

## Market Dominance (CoinGecko)

**All major coins dominance:**
```bash
python3 coinbase_helper.py dominance
```
Shows: BTC, ETH, USDT, USDC, XRP, BNB, SOL, + total market cap

## USDT Dominance (CoinGecko)

**Stablecoin analysis:**
```bash
python3 coinbase_helper.py stablecoins
```
Shows: USDT vs USDC market cap, USDT dominance % among stablecoins

## Detailed Coin Data (CoinGecko)

**Get full data for a coin:**
```bash
python3 coinbase_helper.py coin_data bitcoin
python3 coinbase_helper.py coin_data ethereum
python3 coinbase_helper.py coin_data tether
```

Returns: price, market cap, rank, volume, ATH/ATL, fully diluted valuation

## Common Coin IDs
bitcoin, ethereum, ripple, solana, tether, usd-coin, binance-coin, cardano, polkadot, arbitrum, optimism, dai

## One-Shot Research Sessions

### "What's the market telling us today?"
```bash
source venv/bin/activate && python3 coinbase_helper.py dominance
```

### "How dominant is USDT?"
```bash
source venv/bin/activate && python3 coinbase_helper.py stablecoins
```

### "Track my thesis assets"
```bash
source venv/bin/activate && python3 coinbase_helper.py get_prices BTC-USD ETH-USD XRP-USD
```

### "Compare Layer 2s"
```bash
source venv/bin/activate && python3 coinbase_helper.py get_prices ARB-USD OP-USD MATIC-USD
```

### "Check if Bitcoin is still core"
```bash
source venv/bin/activate && python3 coinbase_helper.py dominance | grep '"btc"'
```

## Output Format

All commands return JSON. Pipe to `python3 -m json.tool` for readable output:

```bash
python3 coinbase_helper.py dominance | python3 -m json.tool
```

## Key Metrics for Investment Decisions

| Metric | Command | What It Tells You |
|--------|---------|------------------|
| USDT dominance | `stablecoins` | Strength of bridge currency |
| BTC dominance | `dominance` | Market maturity / risk appetite |
| XRP vs USDT cap | Compare `get_price` + `stablecoins` | Payment infrastructure thesis viability |
| Total market cap | `dominance` | Overall market health / macro position |
| Asset volatility | `get_price` over time | Risk profile for allocation |
| Sector dominance | `dominance` + compare assets | Which category winning |

## Integration Examples

**Add to conviction-levels.md:**
```bash
python3 coinbase_helper.py stablecoins
# → Add USDT dominance % to your XRP analysis
```

**Update thesis-development.md:**
```bash
python3 coinbase_helper.py dominance
# → Log BTC/ETH dominance for cycle tracking
```

**Track sector-analysis.md:**
```bash
python3 coinbase_helper.py get_prices XRP-USD XLM-USD USDC-USD
# → Compare payment infrastructure options
```

## Notes

- All commands work without authentication for CoinGecko
- Coinbase commands need COINBASE_API_KEY + COINBASE_API_SECRET set
- CoinGecko free tier: ~10-50 calls/minute (enough for research)
- Coinbase: Rate limited by account tier (usually 10+ req/sec)

Start with `dominance` to understand current market structure!
