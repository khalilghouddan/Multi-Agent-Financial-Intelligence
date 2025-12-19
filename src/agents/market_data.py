from typing import Dict, Any
from src.adk.agent import Agent
from src.tools.market_api import MarketDataTool, MarketHistoryTool
from src.tools.news_tool import NewsTool

class AgentMarketData(Agent):
    def __init__(self):
        super().__init__(
            name="AgentMarketData",
            role="Fetch market data and news for requested assets.",
            tools=[MarketDataTool(), MarketHistoryTool(), NewsTool()]
        )

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Fetching market data...")
        market_data = {}
        
        # Decide which symbols to fetch
        symbols = []
        if inputs.get("index"):
            idx = inputs["index"]
            if "S&P 500" in idx: symbols.append("^GSPC")
            elif "NASDAQ" in idx: symbols.append("^IXIC")
            elif "CAC 40" in idx: symbols.append("^FCHI")
            else: symbols.append(idx)
            
        if inputs.get("company"):
            symbols.append(inputs["company"])
            
        data_tool = self.tools[0]
        news_tool = self.tools[2]
        
        fetched_data = []
        fetched_news = []
        
        for sym in symbols:
            self.log(f"Fetching data for {sym}")
            result = data_tool.execute(sym)
            if not result.get("error"):
                fetched_data.append(result)
            
            # Fetch news
            self.log(f"Fetching news for {sym}")
            news = news_tool.execute(query=sym) # Use symbol or company name
            fetched_news.append({"symbol": sym, "articles": news})

        # Fetch general financial news if no specific company/index
        if not symbols:
             news = news_tool.execute(query="Finance")
             fetched_news.append({"symbol": "General", "articles": news})
                
        return {"market_data": fetched_data, "news_data": fetched_news}
