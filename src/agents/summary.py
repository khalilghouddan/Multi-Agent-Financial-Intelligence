from typing import Dict, Any
from src.adk.agent import Agent

class AgentSummary(Agent):
    def __init__(self):
        super().__init__(
            name="AgentSummary",
            role="Format the final response for the user."
        )

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        self.log("Formatting summary...")
        
        # Since this is a lightweight agent, we might just format string templates 
        # OR use a small model. Instructions said "Modèle léger".
        # We'll use python logic for zero-cost speed/safety, or we could use the same Gemini if needed.
        # Let's do a structured text format.
        
        rec = inputs.get("recommendation", "N/A")
        risk = inputs.get("risk_level", "N/A")
        analysis = inputs.get("analysis_result", "N/A")
        
        final_output = f"""
        💰 **FinSight Analysis Report** 💰
        ==================================
        
        📊 **Risk Profile**: {risk}
        
        📈 **Market Analysis**:
        {analysis[:500]}... (truncated for brevity)
        
        💡 **Recommendation**:
        {rec}
        
        ==================================
        *Disclaimer: Not financial advice.*
        """
        
        return {"final_summary": final_output}
