# 🧠 FinSight AI: Multi-Agent Financial Intelligence

> **A powerful Multi-Agent System designed to analyze financial markets in real-time. Built with a custom Agent Development Kit (ADK), it orchestrates specialized agents to provide actionable investment insights.**

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20App-green)
![AI](https://img.shields.io/badge/AI-Multi--Agent-purple)
![License](https://img.shields.io/badge/License-MIT-orange)

## 🚀 Overview

**FinSight AI** helps investors make smarter decisions by combining real-time market data, news sentiment, and AI reasoning. Unlike standard chatbots, FinSight uses a team of **6 specialized agents** that work together in a sequential workflow to validate, analyze, and recommend investment strategies based on your personal risk profile.

## ✨ Key Features

-   🤖 **Multi-Agent Architecture**: Built on a custom **ADK (Agent Development Kit)**, featuring:
    -   `AgentValidator`: Ensures query integrity.
    -   `AgentMarketData`: Fetches live stocks & crypto data (Yahoo Finance).
    -   `AgentAnalysis`: Detects trends & support/resistance levels.
    -   `AgentRisk`: Adapts advice to your risk tolerance.
    -   `AgentRecommendation`: Generates Buy/Hold/Sell signals.
-   📰 **News Integration**: Real-time financial news fetching via NewsAPI.
-   🧠 **Hybrid AI Engine**: seamlessly switches between **Google Gemini (Cloud)** and **Ollama (Local Privacy-First)** models.
-   🎨 **Premium UI**: A responsive, glassmorphism-styled web interface powered by **Flask**.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/finsight-ai.git
    cd finsight-ai
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment:**
    Create a `.env` file in the root directory:
    ```env
    NEWS_API_KEY=your_news_api_key
    GEMINI_API_KEY=your_gemini_key  # Optional if using Local LLM
    USE_LOCAL_LLM=True              # Set to True for Ollama
    LOCAL_MODEL_NAME=mistral        # Model to use with Ollama
    ```

4.  **Run the Application:**
    ```bash
    python run.py
    ```
    Access the app at `http://127.0.0.1:5000`.

## 🏗️ Architecture

The system follows a strict **Sequential Agent Workflow**:

```mermaid
graph LR
    A[Input] --> B(Validator)
    B --> C(Market Data + News)
    C --> D(AI Analyst)
    D --> E(Risk Evaluator)
    E --> F(Recommendation)
    F --> G[Final Summary]
```

## 📜 License

This project is open-source and available under the MIT License.
