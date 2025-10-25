# Investment Research Framework

A structured, documentation-first framework for building defensible investment theses. Think of this as "vibe-coding for investing" - systematic research, pattern extraction, and thesis development.

## Philosophy

This framework helps you move from scattered ideas to a coherent investment strategy by:

1. **Research-driven** - Conduct deep analysis on specific opportunities
2. **Pattern-seeking** - Extract themes across multiple investments
3. **Thesis-building** - Move from individual research to coherent strategy
4. **Iterative refinement** - Update thesis as new information arrives
5. **Transparent reasoning** - Document why you believe what you believe

## Architecture: Two-Repo Design

This framework uses a **separation of concerns**:

- **This repo** (public): The reusable framework - tools, structure, templates
- **Your data repo** (private, encrypted): Your actual research and analysis

This allows you to:
- Share the framework publicly while keeping research private
- Version control both framework and data independently
- Encrypt sensitive data at rest using git-crypt

## What's Included

### Tools & Scripts

- `stock_research_helper.py` - Stock data fetching with caching
- `coinbase_helper.py` - Crypto market data from Coinbase
- `usdt_dominance_tracker.py` - Track stablecoin dominance

### Templates

- `token-analysis-template.md` - Framework for analyzing crypto tokens
- `company-analysis-template.md` - Framework for analyzing companies
- Templates guide you through: thesis, risks, valuation, comparison to alternatives

### Claude Commands

Pre-built prompts for AI-assisted research:
- `/stock-research` - Fetch and analyze stock data
- `/coinbase-price` - Get crypto prices and market data
- `/market-data` - General market analysis

### System Documentation

- `CLAUDE.md` - Complete system overview and philosophy

## Quick Start

### 1. Set Up the Framework

```bash
# Clone this repo
git clone https://github.com/yourusername/investment-research-framework.git
cd investment-research-framework

# Install dependencies
pip install -r requirements.txt

# Copy example config
cp config.example.yaml config.yaml
# Edit config.yaml with your API keys
```

### 2. Create Your Private Data Repo

```bash
# Install git-crypt for encryption
brew install git-crypt gnupg

# Create a private repo for your research
gh repo create investment-research-data --private --clone
cd investment-research-data

# Initialize git-crypt
git-crypt init

# Configure what to encrypt
echo "**/*.md filter=git-crypt diff=git-crypt" > .gitattributes
echo "**/*.json filter=git-crypt diff=git-crypt" >> .gitattributes

# Export encryption key to safe location
git-crypt export-key ~/secure-location/investment-data.key

# Create directory structure
mkdir -p reports/{tokens,companies,projects}
mkdir -p analysis
mkdir -p meta

# Commit and push (files will be encrypted on GitHub)
git add .
git commit -m "Initialize encrypted research repo"
git push
```

### 3. Start Researching

```bash
# Use a template to create your first analysis
cp ../investment-research-framework/templates/token-analysis-template.md reports/tokens/bitcoin-analysis.md

# Fill in your research
# Use the Claude commands to fetch data
# Build your thesis incrementally
```

## Directory Structure (Data Repo)

```
investment-research-data/
├── reports/                 # Individual investment analyses
│   ├── tokens/             # Crypto tokens (XRP, BTC, etc.)
│   ├── companies/          # Public/private companies
│   └── projects/           # Early-stage projects
│
├── analysis/                # Synthesized thinking
│   ├── thesis-development.md      # Your evolving investment thesis
│   ├── sector-analysis.md         # Patterns by category
│   ├── allocation-framework.md    # How pieces fit together
│   └── risk-analysis.md           # Cross-cutting risks
│
└── meta/                    # Tracking & metadata
    ├── research-tracker.json      # Metadata on each report
    ├── conviction-levels.md       # Confidence scores
    └── pattern-log.md             # Discovered insights
```

## Workflow: From Research to Thesis

1. **Research individual opportunities** using templates
2. **Extract patterns** across similar investments
3. **Build thesis** from patterns and insights
4. **Define allocation** based on conviction and risk
5. **Monitor and update** as new information emerges

## Key Principles

### Think in Themes, Not Individual Picks

Your goal isn't to pick winners - it's to identify **why** certain categories will outperform and structure positions accordingly.

### Document Reasoning

Future you needs to understand why you chose this allocation. Write it down.

### Update Continuously

Markets change. New information arrives. Update your thesis, don't defend old beliefs.

### Separate Conviction from Allocation

High conviction doesn't mean large allocation. A 5/5 conviction idea might still be only 2% of portfolio due to risk management.

## Example: XRP Analysis

From token analysis template:
- **Category:** Payments infrastructure
- **Conviction:** 3/5 (good thesis, late entry risk)
- **Thesis:** Digitization of money, but stablecoins competing
- **Recommendation:** 1-2% as part of crypto allocation
- **Key Insight:** Success doesn't require SWIFT replacement

This informs overall thesis:
- Payments infrastructure = key opportunity
- Multiple winners likely (not winner-take-all)
- Diversify within theme

Which affects allocation:
- Bitcoin/Ethereum: Core (50-70% of crypto)
- XRP: Thesis bet (1-2% of total portfolio)

## Configuration

Edit `config.yaml` to add your API keys:

```yaml
apis:
  alpha_vantage:
    api_key: "YOUR_KEY_HERE"
  polygon:
    api_key: "YOUR_KEY_HERE"
  coinbase:
    api_key: "YOUR_KEY_HERE"
```

See `SETUP_AND_INSTALL.md` in your data repo for detailed setup instructions.

## Security Note

This framework is designed to be **public**. Do NOT commit:
- Your actual research (goes in encrypted data repo)
- API keys (use config.yaml, add to .gitignore)
- Personal financial information
- Account credentials

## Contributing

This framework is open for contributions! Ideas for improvements:
- Additional analysis templates
- More data source integrations
- Automated pattern extraction tools
- Backtesting frameworks
- Risk modeling tools

## License

MIT License - Use however you want

## Resources

- Full system documentation: See `CLAUDE.md`
- Setup guide: See your data repo's `SETUP_AND_INSTALL.md`
- Quick reference: See your data repo's `QUICKSTART.md`

---

**Built with Claude Code** - Systematic research for systematic investing
