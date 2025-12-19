from typing import Dict, Any
import os
from src.adk.agent import Agent
from src.adk.llm_service import LLMService

class AgentAnalysis(Agent):
    def __init__(self):
        super().__init__(
            name="AgentAnalysis",
            role="Analyze market trends and data."
        )
        self.llm = LLMService()

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Analyzing market data...")
        market_data = inputs.get("market_data", [])
        news_data = inputs.get("news_data", [])
        timeframe = inputs.get("timeframe", "medium")
        
        # Construct prompt for LLM
        data_str = str(market_data)
        news_str = str(news_data)
        prompt = f"""
        Act as a financial analyst. Analyze the following market data and news for a {timeframe} term investment horizon.
        
        Market Data: {data_str}
        News Headlines: {news_str}
        
        Identify:
        1. Current Trend (Bullish/Bearish/Neutral)
        2. Impact of recent news (Positive/Negative/Mixed)
        3. Key Support/Resistance levels (estimated from data provided)
        4. Volatility assessment
        
        Provide a concise analysis.
        """
        
        analysis = self.llm.generate(prompt)
             
        return {"analysis_result": analysis}
