from flask import Flask, render_template, request, jsonify
import sys
import os
from dotenv import load_dotenv

load_dotenv()


# Add root directory to python path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.adk.core import SequentialAgent
from src.adk.callbacks import LoggingCallback
from src.agents.validator import AgentInputValidator
from src.agents.market_data import AgentMarketData
from src.agents.analysis import AgentAnalysis
from src.agents.risk import AgentRiskEvaluator
from src.agents.recommendation import AgentRecommendation
from src.agents.summary import AgentSummary
from src.memory.memory_service import UserMemory

app = Flask(__name__)
app.secret_key = "finsight_secret_key"

# Initialize Agents
agents_list = [
    AgentInputValidator(),
    AgentMarketData(),
    AgentAnalysis(),
    AgentRiskEvaluator(user_memory=UserMemory(user_id="default_user")),
    AgentRecommendation(),
    AgentSummary()
]

orchestrator = SequentialAgent(agents=agents_list, callbacks=[LoggingCallback()])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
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

        # Run Workflow
        result = orchestrator.run(initial_inputs)

        return render_template('analysis.html', result=result)
    
    except Exception as e:
        return render_template('index.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
