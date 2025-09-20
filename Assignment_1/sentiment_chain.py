import sys
from stock_lookup import get_stock_code
from news_fetcher import fetch_company_news
from analyzer import analyze_sentiment
from mlflow_logger import log_results

def run_chain(company_name: str):
    # Step 1: Get stock code
    stock_code = get_stock_code(company_name)

    # Step 2: Fetch news
    news_list = fetch_company_news(company_name, stock_code)

    # Step 3: Analyze sentiment
    sentiment_json = analyze_sentiment(company_name, stock_code, news_list)

    # Step 4: Log results
    log_results(company_name, stock_code, news_list, sentiment_json)

    print("✅ Sentiment Analysis Result:")
    print(sentiment_json)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python sentiment_chain.py 'Company Name'")
        sys.exit(1)
    run_chain(sys.argv[1])
