# Real-Time Market Sentiment Analyzer

## Setup

1. Clone repo & create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate

2. Install dependencies:
pip install -r requirements.txt



3. Create .env file:
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
MLFLOW_TRACKING_URI=http://127.0.0.1:5000


4. Start MLflow UI:
mlflow ui


5. Run chain:
python sentiment_chain.py "Microsoft"