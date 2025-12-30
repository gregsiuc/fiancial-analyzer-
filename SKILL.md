---
name: financial-analyzer
description: Fetches and analyzes financial statements for public companies. Use when the user asks to analyze a stock, pull financials, review income statements, balance sheets, cash flow, or understand a company's financial health.
---

# Financial Statement Analyzer

## Overview

This skill pulls parsed financial statements from the Alpha Vantage API and provides plain-English analysis of company financials.

## Requirements

- Python 3 with `requests` package
- Alpha Vantage API key (free tier: 25 requests/day)
- Create `.env` file with: `ALPHA_VANTAGE_API_KEY=your_key_here`

## How to Use

### Fetch Financial Data

Run the fetch script to get financial data for any public company:

```bash
python fetch_financials.py AAPL
```

This returns JSON with:
- Company overview (key stats, ratios, market cap)
- Income statement (annual and quarterly)
- Balance sheet (annual and quarterly)
- Cash flow statement (annual and quarterly)

## Analysis Guidelines

When analyzing financials, calculate and interpret these key metrics:

### Profitability
- **Gross Margin**: grossProfit / revenue - How much profit after cost of goods
- **Operating Margin**: operatingIncome / revenue - Profit from core operations
- **Net Margin**: netIncome / revenue - Bottom line profitability
- **Trend**: Compare year-over-year changes

### Growth
- **Revenue Growth**: (current - prior) / prior - Top line momentum
- **Earnings Growth**: (current netIncome - prior) / prior - Bottom line momentum
- **Compare to industry**: 10%+ is generally strong

### Financial Health
- **Current Ratio**: currentAssets / currentLiabilities - Can they pay short-term debts? (>1.5 is healthy)
- **Debt-to-Equity**: totalDebt / totalEquity - How leveraged are they? (<1 is conservative)
- **Free Cash Flow**: operatingCashFlow - capitalExpenditure - Cash available after investments

### Efficiency
- **Return on Equity (ROE)**: netIncome / shareholderEquity - Returns to shareholders (>15% is good)
- **Return on Assets (ROA)**: netIncome / totalAssets - Asset efficiency (>5% is decent)

## Interpretation Style

When presenting analysis:
1. Start with a one-sentence summary of overall financial health
2. Highlight 2-3 key strengths
3. Note 1-2 areas of concern or risk
4. Provide context (industry comparison, historical trends)
5. Keep language accessible - avoid jargon, explain terms when used

## Example Output

"Apple is financially strong with industry-leading margins and a fortress balance sheet.

**Strengths:**
- 44% gross margin shows pricing power
- $60B+ in free cash flow annually
- Net cash position (more cash than debt)

**Watch:**
- iPhone revenue concentration (50%+ of sales)
- Services growth slowing from 25% to 14%

Overall: Excellent financial health with minimal risk."
