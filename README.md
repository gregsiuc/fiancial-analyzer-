# Financial Analyzer

A Claude Code skill that pulls and analyzes financial statements for public companies.

**Features:**
- Fetches income statement, balance sheet, cash flow from Financial Modeling Prep API
- Provides plain-English analysis of key metrics
- Calculates profitability, growth, and financial health indicators

## Installation

### Option 1: Clone directly into your project's skills folder

```bash
cd your-project
mkdir -p .claude/skills
git clone git@github.com:gregsiuc/fiancial-analyzer-.git .claude/skills/financial-analyzer
```

### Option 2: Git submodule (keeps it updateable)

```bash
cd your-project
mkdir -p .claude/skills
git submodule add git@github.com:gregsiuc/fiancial-analyzer-.git .claude/skills/financial-analyzer
```

### Option 3: Direct download

Download this repo and place it in your project's `.claude/skills/financial-analyzer/` directory.

## Setup

1. Get a free API key from [Financial Modeling Prep](https://financialmodelingprep.com/developer)

2. Set the environment variable:
   ```bash
   # Linux/Mac
   export FMP_API_KEY=your_api_key_here

   # Windows
   set FMP_API_KEY=your_api_key_here
   ```

3. Install Python dependency:
   ```bash
   pip install requests
   ```

## Usage

Once installed, Claude will automatically detect when to use the skill. Try prompts like:

- "Analyze Apple's financials"
- "Pull the income statement for MSFT"
- "How is Tesla's financial health?"
- "Compare revenue growth for GOOGL and META"

## Structure

```
financial-analyzer/
├── SKILL.md              # Skill definition (required)
├── fetch_financials.py   # API integration script
├── README.md             # This file
└── .gitignore
```

## License

MIT
