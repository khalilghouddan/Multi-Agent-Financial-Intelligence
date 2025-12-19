from textblob import TextBlob
from typing import Dict, Any
from src.adk.tool import Tool

class SentimentAnalysisTool(Tool):
    def __init__(self):
        super().__init__("SentimentAnalysisTool", "Analyzes sentiment of text.")

    def execute(self, text: str) -> Dict[str, Any]:
        if not text:
             return {"polarity": 0, "subjectivity": 0, "label": "Neutral"}
             
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.1:
            label = "Positive"
        elif polarity < -0.1:
            label = "Negative"
        else:
            label = "Neutral"
            
        return {
            "polarity": polarity,
            "subjectivity": blob.sentiment.subjectivity,
            "label": label
        }
