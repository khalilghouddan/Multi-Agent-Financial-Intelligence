from typing import List, Dict, Any
from .agent import Agent
from .callbacks import AgentCallback
import time

class SequentialAgent:
    def __init__(self, agents: List[Agent], callbacks: List[AgentCallback] = None):
        self.agents = agents
        self.callbacks = callbacks or []

    def run(self, initial_inputs: Dict[str, Any]) -> Dict[str, Any]:
        context = initial_inputs.copy()
        
        for agent in self.agents:
            start_time = time.time()
            self._notify_start(agent, context)
            
            try:
                # Agent processing
                output = agent.process(context)
                
                # Update context with output
                if output:
                    context.update(output)
                    
                self._notify_end(agent, output, start_time)
                
            except Exception as e:
                self._notify_error(agent, e)
                raise e
                
        return context

    def _notify_start(self, agent: Agent, inputs: Dict[str, Any]):
        for callback in self.callbacks:
            callback.on_agent_start(agent, inputs)

    def _notify_end(self, agent: Agent, output: Dict[str, Any], start_time: float):
        duration = time.time() - start_time
        for callback in self.callbacks:
            callback.on_agent_end(agent, output, duration)

    def _notify_error(self, agent: Agent, error: Exception):
        for callback in self.callbacks:
            callback.on_agent_error(agent, error)
