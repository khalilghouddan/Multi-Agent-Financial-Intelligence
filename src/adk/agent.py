from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, List
import logging

logger = logging.getLogger(__name__)

class Agent(ABC):
    def __init__(self, name: str, role: str, model: str = None, tools: List[Any] = None, memory: Any = None):
        self.name = name
        self.role = role
        self.model = model
        self.tools = tools or []
        self.memory = memory

    @abstractmethod
    def process(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process the inputs and return the output.
        Must be implemented by concrete agents.
        """
        pass
    
    def log(self, message: str):
        logger.info(f"[{self.name}] {message}")
