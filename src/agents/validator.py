from typing import Dict, Any
from src.adk.agent import Agent
from src.tools.regex_tool import InputValidatorTool

class AgentInputValidator(Agent):
    def __init__(self):
        super().__init__(
            name="AgentInputValidator", 
            role="Validate and normalize user inputs.",
            tools=[InputValidatorTool()]
        )

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Validating inputs...")
        
        index = inputs.get("index")
        company = inputs.get("company")
        timeframe = inputs.get("timeframe")
        
        validator = self.tools[0]
        is_valid = validator.execute(index=index, company=company, timeframe=timeframe)
        
        if not is_valid:
            error_msg = "Invalid inputs: Please provide 'timeframe' AND ('index' OR 'company')."
            self.log(error_msg)
            raise ValueError(error_msg)

        # Normalize inputs (basic uppercase)
        if index: inputs["index"] = index.upper()
        if company: inputs["company"] = company.upper()
        
        self.log("Inputs valid and normalized.")
        return inputs
