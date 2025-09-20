# Static lookup for demo. Replace with Yahoo/GOAT API if needed.

company_to_ticker = {
    "Apple Inc": "AAPL",
    "Microsoft": "MSFT",
    "Tesla": "TSLA",
    "Amazon": "AMZN",
    "Google": "GOOGL"
}

def get_stock_code(company_name: str) -> str:
    return company_to_ticker.get(company_name, "UNKNOWN")
