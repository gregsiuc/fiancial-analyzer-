#!/usr/bin/env python3
"""
Fetch financial statements from Financial Modeling Prep API.

Usage:
    python fetch_financials.py AAPL
    python fetch_financials.py MSFT --years 5

Requires:
    - FMP_API_KEY environment variable set
    - requests package: pip install requests

API: https://financialmodelingprep.com/developer/docs
"""

import os
import sys
import json
import argparse

try:
    import requests
except ImportError:
    print(json.dumps({
        "error": "requests package not installed",
        "fix": "Run: pip install requests"
    }))
    sys.exit(1)


BASE_URL = "https://financialmodelingprep.com/api/v3"


def get_api_key():
    """Get API key from environment variable."""
    key = os.environ.get("FMP_API_KEY")
    if not key:
        return None
    return key


def fetch_income_statement(ticker: str, api_key: str, years: int = 4) -> dict:
    """Fetch income statement data."""
    url = f"{BASE_URL}/income-statement/{ticker}"
    params = {"apikey": api_key, "limit": years}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_balance_sheet(ticker: str, api_key: str, years: int = 4) -> dict:
    """Fetch balance sheet data."""
    url = f"{BASE_URL}/balance-sheet-statement/{ticker}"
    params = {"apikey": api_key, "limit": years}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_cash_flow(ticker: str, api_key: str, years: int = 4) -> dict:
    """Fetch cash flow statement data."""
    url = f"{BASE_URL}/cash-flow-statement/{ticker}"
    params = {"apikey": api_key, "limit": years}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_ratios(ticker: str, api_key: str, years: int = 4) -> dict:
    """Fetch key financial ratios."""
    url = f"{BASE_URL}/ratios/{ticker}"
    params = {"apikey": api_key, "limit": years}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_company_profile(ticker: str, api_key: str) -> dict:
    """Fetch company profile/overview."""
    url = f"{BASE_URL}/profile/{ticker}"
    params = {"apikey": api_key}
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_all_financials(ticker: str, api_key: str, years: int = 4) -> dict:
    """Fetch all financial data for a company."""
    ticker = ticker.upper()

    result = {
        "ticker": ticker,
        "years_requested": years,
        "data": {}
    }

    # Fetch company profile
    try:
        profile = fetch_company_profile(ticker, api_key)
        if profile:
            result["data"]["profile"] = profile[0] if isinstance(profile, list) else profile
    except Exception as e:
        result["data"]["profile"] = {"error": str(e)}

    # Fetch income statement
    try:
        result["data"]["income_statement"] = fetch_income_statement(ticker, api_key, years)
    except Exception as e:
        result["data"]["income_statement"] = {"error": str(e)}

    # Fetch balance sheet
    try:
        result["data"]["balance_sheet"] = fetch_balance_sheet(ticker, api_key, years)
    except Exception as e:
        result["data"]["balance_sheet"] = {"error": str(e)}

    # Fetch cash flow
    try:
        result["data"]["cash_flow"] = fetch_cash_flow(ticker, api_key, years)
    except Exception as e:
        result["data"]["cash_flow"] = {"error": str(e)}

    # Fetch ratios
    try:
        result["data"]["ratios"] = fetch_ratios(ticker, api_key, years)
    except Exception as e:
        result["data"]["ratios"] = {"error": str(e)}

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Fetch financial statements for a public company"
    )
    parser.add_argument(
        "ticker",
        help="Stock ticker symbol (e.g., AAPL, MSFT, TSLA)"
    )
    parser.add_argument(
        "--years",
        type=int,
        default=4,
        help="Number of years of data to fetch (default: 4)"
    )
    parser.add_argument(
        "--type",
        choices=["all", "income", "balance", "cashflow", "ratios", "profile"],
        default="all",
        help="Type of financial data to fetch (default: all)"
    )

    args = parser.parse_args()

    api_key = get_api_key()
    if not api_key:
        print(json.dumps({
            "error": "FMP_API_KEY environment variable not set",
            "fix": "Get a free API key at https://financialmodelingprep.com/developer and set: export FMP_API_KEY=your_key"
        }, indent=2))
        sys.exit(1)

    try:
        if args.type == "all":
            result = fetch_all_financials(args.ticker, api_key, args.years)
        elif args.type == "income":
            result = {"ticker": args.ticker, "data": {"income_statement": fetch_income_statement(args.ticker, api_key, args.years)}}
        elif args.type == "balance":
            result = {"ticker": args.ticker, "data": {"balance_sheet": fetch_balance_sheet(args.ticker, api_key, args.years)}}
        elif args.type == "cashflow":
            result = {"ticker": args.ticker, "data": {"cash_flow": fetch_cash_flow(args.ticker, api_key, args.years)}}
        elif args.type == "ratios":
            result = {"ticker": args.ticker, "data": {"ratios": fetch_ratios(args.ticker, api_key, args.years)}}
        elif args.type == "profile":
            result = {"ticker": args.ticker, "data": {"profile": fetch_company_profile(args.ticker, api_key)}}

        print(json.dumps(result, indent=2))

    except requests.exceptions.HTTPError as e:
        print(json.dumps({
            "error": f"API request failed: {e}",
            "ticker": args.ticker
        }, indent=2))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({
            "error": str(e),
            "ticker": args.ticker
        }, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
