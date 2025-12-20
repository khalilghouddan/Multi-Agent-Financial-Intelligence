from src.adk.agent import Agent
from src.tools.sentiment import SentimentAnalysisTool

def evaluate_risk(agent, inputs):
    agent.log("Evaluating risk...")
    user_comment = inputs.get("comment", "")
    
    # Default risk
    risk_level = "Medium" 
    
    # Use Sentiment Tool
    sentiment_tool = agent.tools[0]
    sentiment = sentiment_tool.execute(user_comment)
    
    if sentiment['polarity'] < -0.3:
        risk_level = "High"
    elif sentiment['polarity'] > 0.3:
        risk_level = "Low"
        
    return {"risk_level": risk_level}

risk_agent = Agent(
    model="qwen2.5:0.5b",
    name="AgentRiskEvaluator",
    description="Evaluate risk level.",
    process_fn=evaluate_risk,
    tools=[SentimentAnalysisTool()]
)
