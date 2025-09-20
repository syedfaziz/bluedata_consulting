import mlflow
import config

mlflow.set_tracking_uri(config.MLFLOW_TRACKING_URI)
mlflow.set_experiment("AzizAssignment_1_market_sentiment_analyzer")

def log_results(company, stock_code, news_list, sentiment_json):
    with mlflow.start_run():
        mlflow.log_param("company_name", company)
        mlflow.log_param("stock_code", stock_code)
        mlflow.log_text("\n".join(news_list), "news.txt")
        mlflow.log_dict(sentiment_json, "sentiment.json")
