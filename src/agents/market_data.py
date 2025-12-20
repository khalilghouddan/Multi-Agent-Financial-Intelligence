from src.adk.agent import Agent
from src.tools.market_api import MarketDataTool, MarketHistoryTool
from src.tools.news_tool import NewsTool

def fetch_data(agent, inputs):
    agent.log("Fetching market data...")
    market_data = {}
    
    # Decide which symbols to fetch
    symbols = []
    if inputs.get("index"):
        symbols.append("^GSPC" if "s&p" in inputs["index"].lower() else inputs["index"])
    if inputs.get("company"):
        symbols.append(inputs["company"])
            
    # Use tools
    for symbol in symbols:
        # 1. Market Data
        md_tool = agent.tools[0]
        data = md_tool.execute(symbol)
        market_data[symbol] = data
        
        # 2. News
        news_tool = agent.tools[2] 
        news = news_tool.execute(symbol)
        market_data[f"{symbol}_news"] = news
        
    return {"market_data": market_data, "news_data": news} # Keep simple structure for now

market_data_agent = Agent(
    model="qwen2.5:0.5b",
    name="AgentMarketData",
    description="Fetch market data and news.",
    process_fn=fetch_data,
    tools=[MarketDataTool(), MarketHistoryTool(), NewsTool()]
)
