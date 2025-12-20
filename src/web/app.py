from flask import Flask, render_template, request, jsonify, Response
import sys
import os
from dotenv import load_dotenv
import json
import time
from queue import Queue

load_dotenv()


# Add root directory to python path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.adk.core import HybridAgent
from src.adk.callbacks import AgentCallback
from src.adk.llm_service import LLMService
from src.agents.validator import validator_agent
from src.agents.market_data import market_data_agent
from src.agents.analysis import analysis_agent
from src.agents.risk import risk_agent
from src.agents.recommendation import recommendation_agent
from src.agents.summary import summary_agent
from src.memory.memory_service import UserMemory

app = Flask(__name__)
app.secret_key = "finsight_secret_key"

# Global queue for SSE events
progress_queue = Queue()

# Progress tracking callback
class ProgressCallback(AgentCallback):
    def __init__(self):
        self.agent_times = {
            "AgentInputValidator": 0.1,
            "AgentMarketData": 3.0,
            "AgentAnalysis": 15.0,
            "AgentRiskEvaluator": 0.5,
            "AgentRecommendation": 12.0,
            "AgentSummary": 0.5
        }
        self.total_agents = 6
        self.completed_agents = 0
    
    def on_agent_start(self, agent, inputs):
        self.completed_agents += 1
        estimated_time = self.agent_times.get(agent.name, 5.0)
        
        event = {
            "type": "agent_start",
            "agent": agent.name,
            "progress": int((self.completed_agents / self.total_agents) * 100),
            "estimated_time": estimated_time,
            "message": f"🎬 Starting {agent.name}..."
        }
        progress_queue.put(json.dumps(event))
    
    def on_agent_end(self, agent, output, duration):
        event = {
            "type": "agent_end",
            "agent": agent.name,
            "duration": round(duration, 2),
            "message": f"✅ {agent.name} completed in {duration:.2f}s"
        }
        progress_queue.put(json.dumps(event))
    
    def on_agent_error(self, agent, error):
        event = {
            "type": "agent_error",
            "agent": agent.name,
            "error": str(error),
            "message": f"❌ {agent.name} failed: {error}"
        }
        progress_queue.put(json.dumps(event))

# Initialize shared LLM service (avoid creating multiple instances)
shared_llm = LLMService()

# Initialize Agents with shared LLM
user_memory = UserMemory(user_id="default_user")

# Ensure shared LLM is used
analysis_agent.llm = shared_llm
recommendation_agent.llm = shared_llm

# Progress callback
progress_callback = ProgressCallback()

# Hybrid Orchestrator: Sequential → Parallel → Sequential
orchestrator = HybridAgent(
    stages=[
        ('sequential', validator_agent),
        ('sequential', market_data_agent),
        ('parallel', [analysis_agent, risk_agent]),
        ('sequential', recommendation_agent),
        ('sequential', summary_agent)
    ],
    callbacks=[progress_callback]
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/progress')
def progress():
    """SSE endpoint for real-time progress updates"""
    def generate():
        start_time = time.time()
        timeout = 300  # 5 minutes max (increased from 2 minutes)
        
        while True:
            # Check timeout
            if time.time() - start_time > timeout:
                yield f"data: {json.dumps({'type': 'timeout', 'message': 'Timeout reached'})}\n\n"
                break
            
            if not progress_queue.empty():
                data = progress_queue.get()
                yield f"data: {data}\n\n"
                
                # Check if we should stop
                try:
                    event = json.loads(data)
                    if event.get('type') in ['complete', 'error']:
                        break
                except:
                    pass
            else:
                # Send heartbeat every 2 seconds
                yield f"data: {json.dumps({'type': 'heartbeat'})}\n\n"
                time.sleep(2)
    
    return Response(generate(), mimetype='text/event-stream')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # Clear queue before starting
        while not progress_queue.empty():
            progress_queue.get()
        
        # Reset progress callback
        progress_callback.completed_agents = 0
        
        # Extract form data
        index = request.form.get('index')
        company = request.form.get('company')
        timeframe = request.form.get('timeframe')
        comment = request.form.get('comment')

        initial_inputs = {
            "index": index,
            "company": company,
            "timeframe": timeframe,
            "comment": comment
        }

        # Send start event
        progress_queue.put(json.dumps({
            "type": "start",
            "message": "🚀 Starting analysis..."
        }))

        # Run Workflow
        result = orchestrator.run(initial_inputs)

        # Send completion event
        progress_queue.put(json.dumps({
            "type": "complete",
            "message": "✅ Analysis complete!"
        }))

        return render_template('analysis.html', result=result)
    
    except Exception as e:
        import traceback
        traceback.print_exc() # Print full stack trace to console
        print(f"ERROR DATA: {str(e)}")
        progress_queue.put(json.dumps({
            "type": "error",
            "message": f"❌ Error: {str(e)}"
        }))
        return render_template('index.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True, port=5000)

