from typing import Any, Dict, List, Callable
import logging
from src.adk.llm_service import LLMService

logger = logging.getLogger(__name__)

class Agent:
    def __init__(
        self, 
        model: str = "qwen2.5:0.5b", 
        name: str = "Agent", 
        description: str = "", 
        instruction: str = "", 
        tools: List[Any] = None,
        memory: Any = None,
        process_fn: Callable = None,
        output_key: str = "output",
        # Legacy/Compatibility args mapping
        role: str = None
    ):
        self.model = model
        self.name = name
        self.description = description or role or ""
        self.instruction = instruction
        self.tools = tools or []
        self.memory = memory
        self.process_fn = process_fn
        self.output_key = output_key
        self.llm = LLMService()

    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes the agent's logic. 
        If process_fn is provided, executes it.
        Otherwise, runs the LLM based on instruction.
        """
        if self.process_fn:
            return self.process_fn(self, inputs)

        self.log(f"Processing with instruction: {self.instruction[:50]}...")
        
        # simple prompt construction
        prompt = f"""
Agent: {self.name}
Description: {self.description}
Instruction: {self.instruction}

Input Context:
{str(inputs)[:2000]}

Task: Perform the instruction based on the context.
"""
        response = self.llm.generate(prompt)
        return {self.output_key: response}

    def log(self, message: str):
        logger.info(f"[{self.name}] {message}")
