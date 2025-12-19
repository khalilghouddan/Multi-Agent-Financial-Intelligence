from typing import Dict, Any
import os
from src.adk.agent import Agent
from src.adk.llm_service import LLMService

class AgentRecommendation(Agent):
    def __init__(self):
        super().__init__(
            name="AgentRecommendation",
            role="Generate financial recommendations."
        )
        self.llm = LLMService()

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Generating recommendation...")
        analysis = inputs.get("analysis_result", "")
        risk = inputs.get("risk_level", "Medium")
        timeframe = inputs.get("timeframe", "medium")
        market_data = inputs.get("market_data", [])
        
        prompt = f"""
        Based on the following:
        - Market Analysis: {analysis}
        - User Risk Profile: {risk}
        - Timeframe: {timeframe}
        - Data: {market_data}
        
        Generate a strategic recommendation:
        1. Action (BUY / HOLD / SELL)
        2. Allocation % (indicative)
        3. Rationale
        
        Be decisive but prudent.
        """
        
        recommendation = self.llm.generate(prompt)
            
        return {"recommendation": recommendation}
