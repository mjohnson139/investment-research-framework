# Crypto Market Data & Research

Get real-time cryptocurrency prices, market dominance, and stablecoin analysis from Coinbase & CoinGecko APIs.

## Commands

### Coinbase: Individual Ticker Prices

Get price for a single ticker:
```bash
source venv/bin/activate && python3 coinbase_helper.py get_price BTC-USD
```

Get prices for multiple tickers:
```bash
source venv/bin/activate && python3 coinbase_helper.py get_prices BTC-USD ETH-USD XRP-USD
```

### CoinGecko: Market Dominance

Get current market dominance percentages for all major cryptocurrencies:
```bash
source venv/bin/activate && python3 coinbase_helper.py dominance
```

Output includes:
- BTC dominance %
- ETH dominance %
- USDT dominance %
- USDC dominance %
- Total crypto market cap USD
- 24h market cap change %

### CoinGecko: Individual Coin Data

Get detailed market data for a specific coin by CoinGecko ID:
```bash
source venv/bin/activate && python3 coinbase_helper.py coin_data bitcoin
source venv/bin/activate && python3 coinbase_helper.py coin_data ethereum
```

Returns:
- Current price
- Market cap
- 24h volume
- Price % change
- All-time high/low
- Market cap rank

### CoinGecko: Stablecoin Dominance

Get USDT dominance analysis:
```bash
source venv/bin/activate && python3 coinbase_helper.py stablecoins
```

Output includes:
- USDT global dominance %
- USDC global dominance %
- USDT market cap (USD)
- USDC market cap (USD)
- USDT dominance among stablecoins
- Total crypto market cap

## Common Coinbase Tickers

- `BTC-USD` - Bitcoin
- `ETH-USD` - Ethereum
- `XRP-USD` - Ripple
- `SOL-USD` - Solana
- `USDC-USD` - USD Coin
- `USDT-USD` - Tether
- `ARB-USD` - Arbitrum
- `OP-USD` - Optimism

## Common CoinGecko IDs

- `bitcoin` - Bitcoin
- `ethereum` - Ethereum
- `ripple` - Ripple
- `solana` - Solana
- `tether` - Tether (for detailed USDT data)
- `usd-coin` - USD Coin
- `binance-coin` - Binance Coin

## Example Workflow: USDT Research

**Get USDT dominance trend:**
```bash
source venv/bin/activate && python3 coinbase_helper.py stablecoins
# Shows: USDT is 70.56% of USDT+USDC market cap
```

**Check against XRP dominance:**
```bash
source venv/bin/activate && python3 coinbase_helper.py dominance
# Compare USDT (4.89%) vs XRP (3.78%) global dominance
```

**Add to pattern-log.md:**
```markdown
## Market Structure Observation (2025-10-18)

USDT dominance among stablecoins: 70.56%
- USDT: $182B market cap (4.89% of total crypto)
- USDC: $76B market cap (2.04% of total crypto)
- XRP: $141B market cap (3.78% of total crypto)

Implication: Stablecoins ($258B combined) have grown beyond XRP's scope.
XRP thesis success doesn't require winning payment infrastructure if stablecoins dominate.
```

## Integration with Investment Research

Use market data to:
1. **Track conviction levels** - Add dominance % to `meta/conviction-levels.md`
2. **Sector analysis** - Compare related assets' dominance trends
3. **Pattern discovery** - When does USDT dominance change? What drives it?
4. **Thesis validation** - Are prices/volumes consistent with your thesis?
5. **Allocation updates** - Does market structure support your allocation framework?

Store results in reports with timestamps for historical tracking.

## Data Sources

- **Coinbase**: Live trading prices, volume, status (requires API auth)
- **CoinGecko**: Market-wide dominance, fundamentals, rankings (free, no auth)
