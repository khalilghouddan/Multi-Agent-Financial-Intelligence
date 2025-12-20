from abc import ABC, abstractmethod
from typing import Any, Dict
from .agent import Agent

class AgentCallback(ABC):
    @abstractmethod
    def on_agent_start(self, agent: Agent, inputs: Dict[str, Any]):
        pass

    @abstractmethod
    def on_agent_end(self, agent: Agent, output: Dict[str, Any], duration: float):
        pass

    @abstractmethod
    def on_agent_error(self, agent: Agent, error: Exception):
        pass


