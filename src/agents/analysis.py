from src.adk.agent import Agent

# Instantiate generic Agent
analysis_agent = Agent(
    model="qwen2.5:0.5b",
    name="AgentAnalysis",
    description="Analyze market trends and data.",
    instruction="""
Financial Analysis:
Analyze the provided Market Data and News.
Output a brief analysis including:
1. Trend (Bullish/Bearish/Neutral)
2. News Impact
3. Key levels
4. Volatility

Keep it concise (max 150 words).
""",
    output_key="analysis_result",
    tools=[]
)
