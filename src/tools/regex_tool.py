import re
from src.adk.tool import Tool

class RegexValidatorTool(Tool):
    def __init__(self):
        super().__init__("RegexValidatorTool", "Validates strings against regex patterns.")

    def execute(self, text: str, pattern: str) -> bool:
        """
        Validates if the text matches the pattern.
        """
        if not text or not pattern:
            return False
        return bool(re.match(pattern, text))

class InputValidatorTool(Tool):
    def __init__(self):
        super().__init__("InputValidatorTool", "Validates user inputs.")
    
    def execute(self, index: str = None, company: str = None, timeframe: str = None) -> bool:
        """
        Validates the user inputs provided.
        """
        # Rule: At least index or company
        if not index and not company:
            return False
        
        # Rule: Timeframe mandatory
        if not timeframe:
            return False
            
        return True
