from src.adk.agent import Agent
from src.tools.regex_tool import InputValidatorTool

def validate_inputs(agent, inputs):
    agent.log("Validating inputs...")
    index = inputs.get("index")
    company = inputs.get("company")
    
    # Simple validation logic
    if not index and not company:
            return {"valid": False, "error": "No asset specified"}
            
    return {"valid": True, "clean_inputs": inputs}

validator_agent = Agent(
    model="qwen2.5:0.5b",
    name="AgentInputValidator",
    description="Validate user inputs.",
    process_fn=validate_inputs,
    tools=[InputValidatorTool()]
)
