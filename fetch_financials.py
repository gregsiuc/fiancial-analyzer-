#!/usr/bin/env python3
"""
Fetch financial statements from Alpha Vantage API.

Usage:
    python fetch_financials.py AAPL
    python fetch_financials.py MSFT --type income

Requires:
    - ALPHA_VANTAGE_API_KEY environment variable set (or .env file)
    - requests package: pip install requests

API: https://www.alphavantage.co/documentation/
"""

import os
import sys
import json
import argparse
from pathlib import Path

# Load .env file if present
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    pass  # dotenv not installed, use environment variables directly

try:
    import requests
except ImportError:
    print(json.dumps({
        "error": "requests package not installed",
        "fix": "Run: pip install requests"
    }))
    sys.exit(1)


BASE_URL = "https://www.alphavantage.co/query"


def get_api_key():
    """Get API key from environment variable."""
    key = os.environ.get("ALPHA_VANTAGE_API_KEY")
    if not key:
        return None
    return key


def fetch_income_statement(ticker: str, api_key: str) -> dict:
    """Fetch income statement data."""
    params = {
        "function": "INCOME_STATEMENT",
        "symbol": ticker,
        "apikey": api_key
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_balance_sheet(ticker: str, api_key: str) -> dict:
    """Fetch balance sheet data."""
    params = {
        "function": "BALANCE_SHEET",
        "symbol": ticker,
        "apikey": api_key
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_cash_flow(ticker: str, api_key: str) -> dict:
    """Fetch cash flow statement data."""
    params = {
        "function": "CASH_FLOW",
        "symbol": ticker,
        "apikey": api_key
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_company_overview(ticker: str, api_key: str) -> dict:
    """Fetch company overview/profile."""
    params = {
        "function": "OVERVIEW",
        "symbol": ticker,
        "apikey": api_key
    }
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_all_financials(ticker: str, api_key: str) -> dict:
    """Fetch all financial data for a company."""
    ticker = ticker.upper()

    result = {
        "ticker": ticker,
        "data": {}
    }

    # Fetch company overview
    try:
        overview = fetch_company_overview(ticker, api_key)
        if "Error Message" not in overview and "Note" not in overview:
            result["data"]["overview"] = overview
        else:
            result["data"]["overview"] = {"error": overview.get("Error Message") or overview.get("Note")}
    except Exception as e:
        result["data"]["overview"] = {"error": str(e)}

    # Fetch income statement
    try:
        income = fetch_income_statement(ticker, api_key)
        if "Error Message" not in income and "Note" not in income:
            result["data"]["income_statement"] = income
        else:
            result["data"]["income_statement"] = {"error": income.get("Error Message") or income.get("Note")}
    except Exception as e:
        result["data"]["income_statement"] = {"error": str(e)}

    # Fetch balance sheet
    try:
        balance = fetch_balance_sheet(ticker, api_key)
        if "Error Message" not in balance and "Note" not in balance:
            result["data"]["balance_sheet"] = balance
        else:
            result["data"]["balance_sheet"] = {"error": balance.get("Error Message") or balance.get("Note")}
    except Exception as e:
        result["data"]["balance_sheet"] = {"error": str(e)}

    # Fetch cash flow
    try:
        cashflow = fetch_cash_flow(ticker, api_key)
        if "Error Message" not in cashflow and "Note" not in cashflow:
            result["data"]["cash_flow"] = cashflow
        else:
            result["data"]["cash_flow"] = {"error": cashflow.get("Error Message") or cashflow.get("Note")}
    except Exception as e:
        result["data"]["cash_flow"] = {"error": str(e)}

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
        "--type",
        choices=["all", "income", "balance", "cashflow", "overview"],
        default="all",
        help="Type of financial data to fetch (default: all)"
    )

    args = parser.parse_args()

    api_key = get_api_key()
    if not api_key:
        print(json.dumps({
            "error": "ALPHA_VANTAGE_API_KEY environment variable not set",
            "fix": "Get a free API key at https://www.alphavantage.co/support/#api-key and add to .env file: ALPHA_VANTAGE_API_KEY=your_key"
        }, indent=2))
        sys.exit(1)

    try:
        if args.type == "all":
            result = fetch_all_financials(args.ticker, api_key)
        elif args.type == "income":
            data = fetch_income_statement(args.ticker, api_key)
            result = {"ticker": args.ticker, "data": {"income_statement": data}}
        elif args.type == "balance":
            data = fetch_balance_sheet(args.ticker, api_key)
            result = {"ticker": args.ticker, "data": {"balance_sheet": data}}
        elif args.type == "cashflow":
            data = fetch_cash_flow(args.ticker, api_key)
            result = {"ticker": args.ticker, "data": {"cash_flow": data}}
        elif args.type == "overview":
            data = fetch_company_overview(args.ticker, api_key)
            result = {"ticker": args.ticker, "data": {"overview": data}}

        # Check for API errors in response
        if "Error Message" in str(result):
            print(json.dumps(result, indent=2))
            sys.exit(1)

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
