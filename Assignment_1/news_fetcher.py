# Dummy fetcher. Replace with BraveSearch, YahooFinanceNewsTool, or Exa in LangChain.

def fetch_company_news(company_name: str, stock_code: str):
    # In real case: call LangChain search tool
    # Example with Brave:
    # from langchain_community.tools import BraveSearch
    # search = BraveSearch(api_key=BRAVE_API_KEY)
    # return search.run(f"{company_name} stock news")

    dummy_news = [
        f"{company_name} ({stock_code}) reports higher Q2 earnings due to cloud growth.",
        f"{company_name} announces partnership with OpenAI to expand AI services.",
        f"Analysts predict {company_name}'s stock could rise 10% in the next quarter."
    ]
    return dummy_news
