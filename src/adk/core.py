from typing import List, Dict, Any
from .agent import Agent
from .callbacks import AgentCallback
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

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


class ParallelAgent:
    """Executes multiple agents in parallel using ThreadPoolExecutor."""
    
    def __init__(self, agents: List[Agent], callbacks: List[AgentCallback] = None, max_workers: int = None):
        self.agents = agents
        self.callbacks = callbacks or []
        self.max_workers = max_workers or min(len(agents), 4)

    def run(self, initial_inputs: Dict[str, Any]) -> Dict[str, Any]:
        context = initial_inputs.copy()
        
        def execute_agent(agent: Agent, agent_context: Dict[str, Any]) -> tuple:
            """Execute a single agent and return (agent, output, duration, error)."""
            start_time = time.time()
            self._notify_start(agent, agent_context)
            
            try:
                output = agent.process(agent_context.copy())
                duration = time.time() - start_time
                self._notify_end(agent, output, start_time)
                return (agent, output, duration, None)
            except Exception as e:
                self._notify_error(agent, e)
                return (agent, None, time.time() - start_time, e)
        
        # Execute all agents in parallel
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(execute_agent, agent, context): agent for agent in self.agents}
            
            for future in as_completed(futures):
                agent, output, duration, error = future.result()
                
                if error:
                    raise error
                
                # Merge outputs into context
                if output:
                    context.update(output)
        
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


class HybridAgent:
    """Orchestrator that supports both sequential and parallel execution stages."""
    
    def __init__(self, stages: List[tuple], callbacks: List[AgentCallback] = None):
        """
        Args:
            stages: List of tuples (execution_mode, agents)
                    execution_mode: 'sequential' or 'parallel'
                    agents: List[Agent] or single Agent
        """
        self.stages = stages
        self.callbacks = callbacks or []

    def run(self, initial_inputs: Dict[str, Any]) -> Dict[str, Any]:
        context = initial_inputs.copy()
        
        for mode, agents in self.stages:
            # Normalize to list
            if not isinstance(agents, list):
                agents = [agents]
            
            if mode == 'sequential':
                orchestrator = SequentialAgent(agents, self.callbacks)
            elif mode == 'parallel':
                orchestrator = ParallelAgent(agents, self.callbacks)
            else:
                raise ValueError(f"Unknown execution mode: {mode}")
            
            # Execute stage and update context
            stage_output = orchestrator.run(context)
            context.update(stage_output)
        
        return context

