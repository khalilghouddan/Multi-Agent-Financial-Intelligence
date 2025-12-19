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

class LoggingCallback(AgentCallback):
    def on_agent_start(self, agent: Agent, inputs: Dict[str, Any]):
        print(f"🎬 [START] Agent: {agent.name}")

    def on_agent_end(self, agent: Agent, output: Dict[str, Any], duration: float):
        print(f"✅ [END] Agent: {agent.name} (Duration: {duration:.2f}s)")

    def on_agent_error(self, agent: Agent, error: Exception):
        print(f"❌ [ERROR] Agent: {agent.name}: {error}")
