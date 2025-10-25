# Stock & ETF Research Commands

Quick reference for researching stocks and ETFs for your FirstTrade Roth IRA.

## Activate Venv First
```bash
source venv/bin/activate
```

## Your Portfolio Now

```bash
python3 stock_research_helper.py portfolio AAPL 100 BLOK 50 COIN 4 MARA 25
```

Output: Current values, 1-year returns, total portfolio performance

## Research BTC ETF Options

```bash
python3 stock_research_helper.py btc_etfs
```

Compares: IBIT, FBTC, GBTC, BITO
- Prices, 1-year returns, expense ratios

## Research ETH ETF Options

```bash
python3 stock_research_helper.py eth_etfs
```

Compares: ETHE, FETH

## Compare Any Stocks/ETFs

```bash
# Compare BTC ETFs
python3 stock_research_helper.py compare IBIT FBTC GBTC

# Compare to MSTR (BTC Treasury)
python3 stock_research_helper.py compare IBIT MSTR BLOK

# Custom comparison
python3 stock_research_helper.py compare STOCK1 STOCK2 STOCK3
```

## Analyze BTC Proxy Plays

```bash
python3 stock_research_helper.py btc_proxies
```

Compares: MSTR, BLOK, COIN
Shows: Price, 1-year return, P/E ratio, why each is different

## Get Full Data on Any Stock

```bash
python3 stock_research_helper.py stock_data GBTC
python3 stock_research_helper.py stock_data IBIT
python3 stock_research_helper.py stock_data MSTR
```

Returns:
- Current price
- 52-week high/low
- Market cap
- P/E ratio
- Dividend yield
- Expense ratio (ETFs)
- 1-year return
- Full description

## Common Research Sessions

### "Should I sell MARA and buy BTC exposure?"
```bash
source venv/bin/activate
python3 stock_research_helper.py stock_data MARA
python3 stock_research_helper.py btc_etfs
# Compare returns, fees, thesis alignment
```

### "What's the best BTC ETF?"
```bash
source venv/bin/activate
python3 stock_research_helper.py compare IBIT FBTC GBTC
# Look for: Lowest expense ratio, best 1-year return
# → FBTC (0.15%) or IBIT (0.25%) likely best
```

### "Is MSTR better than ETFs?"
```bash
source venv/bin/activate
python3 stock_research_helper.py compare IBIT MSTR
# MSTR: Direct BTC treasury, higher volatility
# IBIT: Pure BTC spot, lower fees, more liquid
```

### "What should I reallocate?"
```bash
source venv/bin/activate
python3 stock_research_helper.py portfolio AAPL 100 BLOK 50 COIN 4 MARA 25
python3 stock_research_helper.py btc_proxies
# Options:
# - Sell MARA (3.65% YTD), buy IBIT (+54% YTD)
# - Reduce COIN, add FBTC for lower fees
# - Keep BLOK (up 79% YTD!)
```

## Data You Get Per Stock

| Data | What It Tells You |
|------|------------------|
| Current Price | Entry point for new positions |
| 1-Year Return | Has it beaten the market? |
| Expense Ratio | Fees eating your returns (ETFs) |
| P/E Ratio | Valuation relative to earnings |
| Market Cap | Size and liquidity of investment |
| 52-Week High/Low | Price trend and volatility |
| Dividend Yield | Passive income if any |

## Integration with Investment Research

### Update conviction-levels.md
```bash
python3 stock_research_helper.py btc_etfs
# Add: IBIT conviction 4/5 (pure BTC, low fees)
# Add: MSTR conviction 2/5 (BTC proxy, higher vol)
```

### Document in sector-analysis.md
```bash
python3 stock_research_helper.py compare IBIT FBTC GBTC MSTR
# Add: BTC exposure comparison
# Note: Why ETFs better than proxy plays in Roth IRA
```

### Track in allocation-framework.md
```bash
python3 stock_research_helper.py portfolio AAPL 100 ...
# Update: Current allocation percentages
# Plan: How to reach 20-30% crypto target
```

## Recommended Reading for Each

**Before buying IBIT:**
- Check: Expense ratio (should be ~0.25%)
- Check: 1-year return (should track BTC closely)
- Consider: Liquidity (AUM > $5B is good)

**Before selling MARA:**
- Check: 1-year return vs BTC (+3.65% vs +54%)
- Consider: Tax consequences (gains realized)
- Confirm: No conviction change in mining thesis

**Before adding to COIN:**
- Check: P/E ratio (compare to market)
- Check: 1-year return (+52.59% is strong)
- Consider: Risk concentration (4 shares is small but volatile)

## Expense Ratio Impact (10-Year Roth IRA)

Starting: $10,000
Annual return: 10%
Final (FBTC @0.15%): $25,937
Final (GBTC @1.50%): $24,700
**Difference: $1,237 in fees paid**

Lower fees = More capital compounding tax-free!

## Notes

- All data is real-time or end-of-day
- Returns are annualized 1-year figures
- P/E ratio unavailable for some new ETFs
- Expense ratios loaded from fund documentation
- Market cap may show $0 for very new ETFs

Start with `portfolio` command to see current holdings, then `btc_etfs` to research your next move!
