from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_openai import AzureChatOpenAI
import config

# Define schema
response_schemas = [
    ResponseSchema(name="company_name", description="Name of the company"),
    ResponseSchema(name="stock_code", description="Ticker symbol"),
    ResponseSchema(name="newsdesc", description="Summary of news"),
    ResponseSchema(name="sentiment", description="Positive/Negative/Neutral"),
    ResponseSchema(name="people_names", description="List of people"),
    ResponseSchema(name="places_names", description="List of places"),
    ResponseSchema(name="other_companies_referred", description="List of companies"),
    ResponseSchema(name="related_industries", description="List of industries"),
    ResponseSchema(name="market_implications", description="Impact on market"),
    ResponseSchema(name="confidence_score", description="Confidence between 0 and 1"),
]
parser = StructuredOutputParser.from_response_schemas(response_schemas)

# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a financial news sentiment analyzer."),
#     ("user", "Analyze the following news for {company} ({ticker}):\n{news}")
# ])

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a financial news sentiment analyzer."),
    ("user", "Analyze the following news for {company} ({ticker}) and return structured JSON.\n"
             "{format_instructions}\n\nNews:\n{news}")
])


llm = AzureChatOpenAI(
    deployment_name=config.AZURE_OPENAI_DEPLOYMENT,
    azure_endpoint=config.AZURE_OPENAI_ENDPOINT,
    api_key=config.AZURE_OPENAI_API_KEY,
    api_version = config.OPENAI_API_VERSION,
    temperature=0
)

def analyze_sentiment(company: str, ticker: str, news_list: list):
    news_text = "\n".join(news_list)
    # # formatted_prompt = prompt.format_messages(company=company, ticker=ticker, news=news_text)
    formatted_prompt = prompt.format_messages(company=company, ticker=ticker,
                                                news=news_text,
                                                format_instructions=parser.get_format_instructions()
                                            )
    result = llm(formatted_prompt)
    # result = llm.invoke("Hi How are you")
    # print(f"result is : \n {result}")
    return parser.parse(result.content)
