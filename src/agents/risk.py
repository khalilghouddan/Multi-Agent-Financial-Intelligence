from typing import Dict, Any
from src.adk.agent import Agent
from src.tools.sentiment import SentimentAnalysisTool

class AgentRiskEvaluator(Agent):
    def __init__(self, user_memory=None):
        super().__init__(
            name="AgentRiskEvaluator",
            role="Evaluate risk level based on user profile and comment.",
            tools=[SentimentAnalysisTool()],
            memory=user_memory
        )

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Evaluating risk...")
        user_comment = inputs.get("comment", "")
        
        # Default risk
        risk_level = "Medium" 
        
        # 1. Analyze sentiment/content of comment
        if user_comment:
            sentiment_tool = self.tools[0]
            sentiment = sentiment_tool.execute(user_comment)
            
            # Simple heuristic mapping
            comment_lower = user_comment.lower()
            if "safe" in comment_lower or "low risk" in comment_lower or "secure" in comment_lower:
                risk_level = "Low"
            elif "aggressive" in comment_lower or "high risk" in comment_lower or "growth" in comment_lower:
                risk_level = "High"
            else:
                 # Adjust based on sentiment if ambiguous
                 pass
        
        # 2. Check User Memory for historical profile
        if self.memory:
            historical_risk = self.memory.get("risk_profile")
            if historical_risk:
                self.log(f"Found historical risk profile: {historical_risk}")
                # Logic to combine historical with current could go here
                # For now, current preference overrides or defaults to historical if no current comment
                if not user_comment:
                    risk_level = historical_risk

        # Persist new risk if meaningful? 
        # For this demo, maybe we just update if it changed
        if self.memory:
            self.memory.set("risk_profile", risk_level)

        return {"risk_level": risk_level}
