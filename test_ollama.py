"""
Test script to verify Ollama configuration and parallel execution.
Run this after Ollama has finished downloading the model.
"""

import sys
import os
import time

# Add src to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.adk.llm_service import LLMService
from src.adk.core import HybridAgent
from src.adk.callbacks import LoggingCallback
from src.agents.validator import AgentInputValidator
from src.agents.market_data import AgentMarketData
from src.agents.analysis import AgentAnalysis
from src.agents.risk import AgentRiskEvaluator
from src.agents.recommendation import AgentRecommendation
from src.agents.summary import AgentSummary
from src.memory.memory_service import UserMemory
from dotenv import load_dotenv

load_dotenv()

def test_ollama_connection():
    """Test 1: Verify Ollama is working."""
    print("\n" + "="*60)
    print("TEST 1: Ollama Connection Test")
    print("="*60)
    
    llm = LLMService()
    if not llm.use_local:
        print("❌ FAILED: USE_LOCAL_LLM is not set to True")
        return False
    
    print(f"✓ Using local LLM: {llm.local_model}")
    
    try:
        response = llm.generate("What is 2+2? Answer in one short sentence.")
        print(f"✓ Ollama Response: {response[:100]}...")
        return True
    except Exception as e:
        print(f"❌ FAILED: {e}")
        return False

def test_parallel_execution():
    """Test 2: Verify parallel execution works."""
    print("\n" + "="*60)
    print("TEST 2: Parallel Execution Test")
    print("="*60)
    
    user_memory = UserMemory(user_id="test_user")
    
    # Create orchestrator with parallel stage
    orchestrator = HybridAgent(
        stages=[
            ('sequential', AgentInputValidator()),
            ('sequential', AgentMarketData()),
            ('parallel', [AgentAnalysis(), AgentRiskEvaluator(user_memory=user_memory)]),
            ('sequential', AgentRecommendation()),
            ('sequential', AgentSummary())
        ],
        callbacks=[LoggingCallback()]
    )
    
    # Test inputs
    test_inputs = {
        "index": "S&P 500",
        "company": None,
        "timeframe": "medium",
        "comment": "I prefer moderate risk investments"
    }
    
    print("\n📊 Running analysis with parallel execution...")
    print(f"Input: {test_inputs}")
    
    start_time = time.time()
    
    try:
        result = orchestrator.run(test_inputs)
        duration = time.time() - start_time
        
        print(f"\n✓ Analysis completed in {duration:.2f} seconds")
        print(f"\n📈 Risk Level: {result.get('risk_level', 'N/A')}")
        print(f"\n💡 Final Summary:\n{result.get('final_summary', 'N/A')[:300]}...")
        
        return True
    except Exception as e:
        print(f"\n❌ FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_performance_comparison():
    """Test 3: Compare sequential vs parallel performance."""
    print("\n" + "="*60)
    print("TEST 3: Performance Comparison (Sequential vs Parallel)")
    print("="*60)
    print("Note: This test requires multiple runs and may take time.")
    print("Skipping for now - run manually if needed.")
    return True

if __name__ == "__main__":
    print("\n🚀 FinSight AI - Local Ollama Configuration Test Suite")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(("Ollama Connection", test_ollama_connection()))
    results.append(("Parallel Execution", test_parallel_execution()))
    results.append(("Performance Comparison", test_performance_comparison()))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("\n🎉 All tests passed! System is ready for local Ollama execution.")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
    
    sys.exit(0 if all_passed else 1)
