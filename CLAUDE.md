# Investment Research System

**Purpose:** Develop a coherent investment thesis for a 5-year high-risk/high-reward retirement portfolio by researching opportunities, analyzing patterns, and building a defensible allocation framework.

---

## Philosophy

This system applies the same structured, documentation-first approach you use in `~/dev/vibe-coding` to personal investment research:

1. **Research-driven** - Conduct deep analysis on specific opportunities
2. **Pattern-seeking** - Extract themes that emerge across multiple investments
3. **Thesis-building** - Move from individual research → coherent strategy
4. **Iterative refinement** - Update thesis as new information arrives
5. **Transparent reasoning** - Document why you believe what you believe

---

## Directory Structure

```
~/research/investment-research/
├── CLAUDE.md                          # This file - system overview
├── README.md                          # Quick reference & current thesis summary
│
├── reports/                           # All research documents
│   ├── tokens/                        # Crypto tokens (XRP, etc.)
│   │   ├── xrp-investment-analysis.md
│   │   ├── ftmx-investment-analysis.md
│   │   └── [other tokens]
│   ├── companies/                     # Public/private companies
│   │   ├── gemini-exchange-analysis.md
│   │   └── [other companies]
│   ├── projects/                      # Early-stage projects
│   │   └── [projects]
│   └── index.md                       # Master index of all reports
│
├── analysis/                          # Synthesized thinking
│   ├── thesis-development.md          # Your evolving investment thesis
│   ├── sector-analysis.md             # Patterns by category (crypto, fintech, etc.)
│   ├── allocation-framework.md        # How pieces fit together + recommended %
│   ├── risk-analysis.md               # Cross-cutting risk factors
│   ├── thesis-journal.md              # Evolution over time
│   └── alternatives-evaluated.md      # Opportunities rejected & why
│
├── meta/                              # Tracking & metadata
│   ├── research-tracker.json          # Metadata on each report (date, conviction, status)
│   ├── conviction-levels.md           # Confidence scores for each investment
│   ├── pattern-log.md                 # Discoveries: themes, contradictions, insights
│   └── update-log.md                  # What changed and when
│
├── .claude/commands/                  # AI-assisted research workflows
│   ├── ingest-report.md               # Process & analyze new research
│   ├── extract-patterns.md            # Find themes across reports
│   ├── build-thesis.md                # Generate thesis from analysis
│   ├── compare-investments.md         # Side-by-side analysis
│   ├── allocation-optimizer.md        # Suggest portfolio allocation
│   └── risk-assessment.md             # Analyze cross-portfolio risks
│
└── .gitignore                         # Track in git
```

---

## Research Categories

### **Tokens** (`reports/tokens/`)
Individual cryptocurrency tokens analyzed for investment potential.

**Metadata tracked:**
- Current price & market cap
- Use case / thesis
- Conviction level (1-5)
- Recommendation (allocation %, hold/pass)
- Status (researched, monitoring, passed)
- Last updated

**Examples:** XRP (payments infrastructure), Solana (scalable blockchain)

---

### **Companies** (`reports/companies/`)
Public/private companies offering exposure to investment themes.

**Metadata tracked:**
- Company stage (public, pre-IPO, private)
- Financial metrics (revenue, profitability)
- Market position & competitive analysis
- Conviction level
- Recommendation
- Last updated

**Examples:** Gemini (regulated crypto exchange), traditional fintech

---

### **Projects** (`reports/projects/`)
Early-stage projects with high upside but high execution risk.

**Metadata tracked:**
- Development stage (testnet, mainnet, production)
- Team transparency
- Execution risk assessment
- Conviction level
- Recommendation
- Last updated

**Examples:** FTMX (Layer 2 + social), emerging blockchain projects

---

## Analysis Files

### **thesis-development.md**
Your evolving investment thesis. Think of this as your "investment manifesto."

**Structure:**
- Core belief: What do you believe about the future that motivates this portfolio?
- 5-year outlook: What's the macro environment you're betting on?
- Allocation strategy: How should capital be distributed?
- Entry/exit rules: When do you buy? When do you sell?
- Risk management: What's your max drawdown tolerance?
- Success metrics: How will you measure if the thesis is working?

**Updated:** Continuously as new research informs your thinking

---

### **sector-analysis.md**
Patterns that emerge when comparing multiple investments in the same category.

**Example sections:**
- **Crypto Payments**: XRP vs Stellar vs USDC - what's the winner?
- **Layer 2 Solutions**: Comparing different scaling approaches
- **Regulatory Environment**: How does policy shift opportunities?
- **Risk Patterns**: What risks appear across multiple investments?

---

### **allocation-framework.md**
How pieces fit together to form a complete portfolio.

**Structure:**
- Core holdings (60-70%): Proven, lower-volatility base
- Growth plays (20-30%): Higher conviction bets
- Speculation (5-10%): "Lottery ticket" positions
- Cash/stability (5-10%): Rebalancing buffer

**Updates:** As thesis evolves and conviction changes

---

### **pattern-log.md**
A running list of insights discovered across your research.

**Examples:**
- "Regulatory clarity is the biggest catalyst for crypto projects"
- "Projects with fragmented teams struggle with execution"
- "Stablecoins are eating XRP's use case"
- "Team transparency correlates with project success"

---

## Metadata System

### **research-tracker.json**
Structured data on each report for easy querying and analysis.

```json
{
  "reports": [
    {
      "id": "xrp-001",
      "title": "XRP Investment Analysis for 5-Year Retirement Portfolio",
      "category": "token",
      "ticker": "XRP",
      "date_researched": "2025-10-18",
      "conviction": 3,
      "recommendation": "1-2% allocation",
      "status": "active",
      "last_updated": "2025-10-18",
      "thesis_relevance": ["digitization-of-money", "institutional-adoption"],
      "key_risks": ["stablecoin-competition", "regulatory-uncertainty", "centralization"],
      "alternatives_discussed": ["XLM", "USDC", "Stellar"]
    },
    {
      "id": "gemini-001",
      "title": "Gemini Exchange Analysis",
      "category": "company",
      "ticker": "GMNI",
      "date_researched": "2025-10-18",
      "conviction": 1,
      "recommendation": "pass",
      "status": "research-complete",
      "last_updated": "2025-10-18",
      "thesis_relevance": [],
      "key_risks": ["execution", "competitive-positioning", "burn-rate"]
    }
  ]
}
```

---

### **conviction-levels.md**
Quick reference for how confident you are in each opportunity.

**Scale:**
- **5** = Core holding, highest conviction
- **4** = Strong conviction, good allocation
- **3** = Moderate conviction, satellite position
- **2** = Interesting but uncertain, monitoring
- **1** = Pass / insufficient data

**Format:**
```markdown
## High Conviction (4-5)
- XRP: 3 (moderate - good thesis, late entry risk)

## Medium Conviction (2-3)
- Bitcoin: 4 (core holding)
- Ethereum: 4 (core holding)

## Low Conviction (1-2)
- FTMX: 2 (speculative, monitoring)
- Gemini: 1 (pass)
```

---

## Workflow: From Report to Thesis

### Stage 1: Ingest New Research
- Save report to appropriate category (`reports/tokens/`, etc.)
- Add metadata to `research-tracker.json`
- Tag key themes and risks

### Stage 2: Extract Patterns
- Compare with existing research in same category
- Identify contradictions or confirmations
- Note new insights in `pattern-log.md`

### Stage 3: Update Thesis
- Does this change your conviction on existing positions?
- Does this reveal a new opportunity or threat?
- Update `sector-analysis.md` if category changed
- Update `allocation-framework.md` if thesis shifts

### Stage 4: Risk Assessment
- What could break this thesis?
- Which investments are correlated?
- What's your max loss scenario?

### Stage 5: Document
- Update `thesis-development.md` with new thinking
- Record what changed and why in `update-log.md`
- Commit changes with clear message

---

## Investment Thesis Framework

Your thesis should answer these questions:

**1. Core Conviction**
What do you believe about the world that most investors don't?

*Example:* "Institutional adoption of blockchain is accelerating, but the winners won't be obvious. We're in the middle of a reshuffling—established players (Bitcoin, Ethereum) will mature, but specialized use cases (payments, DeFi) are still being decided."

**2. Time Horizon**
You're targeting 5 years to retirement. How does this shape strategy?

*Implications:*
- Can't wait decades for moonshots
- But *can* tolerate 1-2 major drawdowns if you believe in recovery
- Should favor catalysts that appear in next 24-36 months

**3. Risk Tolerance**
You want high-risk/high-reward. What does that mean operationally?

*Constraints:*
- No single investment should kill your retirement
- Portfolio-level volatility okay; individual bets should be sized appropriately
- Emergency fund must be separate and sacrosanct

**4. Allocation Strategy**
How do you balance your thesis across multiple investments?

*Framework:*
- Core positions (Bitcoin, Ethereum): 50-70% of crypto
- Thesis bets (XRP, payments, Layer 2): 20-30%
- Speculation (early projects): 5-10%
- Cash/stables: 5-10%

**5. Entry/Exit Rules**
When do you buy? When do you take profits? When do you cut losses?

*Example:*
- Buy XRP on 30%+ corrections or per dollar-cost averaging schedule
- Take profits at 2-3x via rebalancing
- Exit position if conviction thesis breaks (e.g., USDC dominates payments)

**6. Success Metrics**
How will you know if your thesis is working?

*Examples:*
- Portfolio compounds at 15%+ annualized (accounting for volatility)
- Individual positions track or outperform thesis milestones
- Thesis patterns correctly predict opportunity/risk

---

## Commands & Agents

Your `.claude/commands/` directory contains prompts for AI-assisted analysis:

### `/ingest-report`
**Input:** New research document
**Output:** Analyzed report with metadata extracted, key insights highlighted, added to system

### `/extract-patterns`
**Input:** List of reports to compare
**Output:** Pattern analysis - what themes emerge? What contradicts? What's consistent?

### `/build-thesis`
**Input:** All current analysis and reports
**Output:** Updated investment thesis document with recommended allocation

### `/compare-investments`
**Input:** Two or more investments to compare
**Output:** Side-by-side analysis of risk/reward, thesis relevance, recommendations

### `/allocation-optimizer`
**Input:** Thesis + conviction levels + constraints
**Output:** Suggested portfolio allocation with rationale

### `/risk-assessment`
**Input:** Current allocation
**Output:** Risk analysis - correlation, drawdown scenarios, concentration

---

## Getting Started

1. **Organize existing reports**
   - Move your 5 research documents to `reports/` in appropriate categories
   - Run `/ingest-report` on each

2. **Extract initial patterns**
   - Run `/extract-patterns` to identify themes across your research
   - Record insights in `pattern-log.md`

3. **Build thesis v1**
   - Run `/build-thesis` based on current research
   - Document in `thesis-development.md`

4. **Establish baseline**
   - Define conviction levels for each investment
   - Create initial allocation framework
   - Document decision rationale

5. **Ongoing research**
   - Add new reports to `reports/`
   - Run `/extract-patterns` after each addition
   - Update thesis incrementally

---

## Key Principles

### Think in Themes, Not Individual Stocks
Your goal isn't to pick winners—it's to identify *why* you believe certain categories will outperform and structure positions accordingly.

### Document Reasoning
Future you needs to understand why you chose this allocation. Write it down.

### Update Continuously
Markets change. New information arrives. Update your thesis, don't defend old beliefs.

### Separate Conviction from Allocation
High conviction doesn't mean large allocation. A 5/5 conviction idea might still be only 2% of portfolio due to risk management.

### Test Your Thesis
Can you articulate your thesis in one paragraph? If not, it's not clear enough.

---

## Quick Reference

**Files to Update Regularly:**
- `thesis-development.md` - Your core thinking
- `conviction-levels.md` - How confident you are
- `pattern-log.md` - What you're learning
- `allocation-framework.md` - How to deploy capital

**Files to Review:**
- `sector-analysis.md` - When evaluating new opportunities in a category
- `alternatives-evaluated.md` - Why you passed on certain ideas
- `update-log.md` - How your thinking has evolved

**Commands to Run:**
- After adding research: `/ingest-report`
- When comparing opportunities: `/compare-investments`
- To update thesis: `/build-thesis`
- To check risk: `/risk-assessment`

---

## Example: How XRP Fits

From your XRP research:
- **Category:** Token (payments infrastructure)
- **Conviction:** 3/5 (moderate - good thesis, late entry risk)
- **Thesis:** Digitization of money thesis, but stablecoins competing
- **Recommendation:** 1-2% of portfolio as part of 5-8% crypto allocation
- **Alternatives:** XLM (more decentralized), USDC (more stable)
- **Key Insight:** Success doesn't require SWIFT replacement, just capturing niche payment corridors

This informs your thesis:
- Payments infrastructure is key opportunity in 5-year horizon
- Multiple winners likely (not winner-take-all)
- Risk management essential given volatility

Which affects allocation:
- Bitcoin/Ethereum: Core (50-70% of crypto)
- XRP: Thesis bet (1-2% of total portfolio)
- Alternatives: Diversify within theme

---

## Notes

- This system is yours to evolve. Add sections, change structure as you learn
- Use it to build conviction, not to validate existing beliefs
- Your job is to find patterns *you* see that the market hasn't priced in yet
- The thesis is the output; research is the input

**Status:** Ready to populate with your research

---

**System Version:** 1.0
**Created:** October 2025
**Last Updated:** October 2025
