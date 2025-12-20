from src.adk.agent import Agent

# Instantiate generic Agent
recommendation_agent = Agent(
    model="qwen2.5:0.5b",
    name="AgentRecommendation",
    description="Generate financial recommendations.",
    instruction="""
Based on the provided Analysis, Risk Level, and Timeframe:

Provide a recommendation (max 100 words):
1. Action (BUY/HOLD/SELL)
2. Allocation %
3. Brief rationale

Be concise and decisive.
""",
    output_key="recommendation",
    tools=[]
)
