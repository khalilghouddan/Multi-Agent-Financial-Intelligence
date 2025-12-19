import requests
import os
from src.adk.tool import Tool
from typing import Dict, Any, List

class NewsTool(Tool):
    def __init__(self):
        super().__init__("NewsTool", "Fetches financial news using NewsAPI.org.")
        self.api_key = os.getenv("NEWS_API_KEY")

    def execute(self, query: str = "Finance", language: str = "en") -> List[Dict[str, Any]]:
        if not self.api_key:
             return [{"title": "News API Key not set. No news available.", "source": "System"}]

        url = "https://newsapi.org/v2/everything"
        params = {
            "q": query,
            "apiKey": self.api_key,
            "language": language,
            "sortBy": "publishedAt",
            "pageSize": 5
        }
        
        try:
            response = requests.get(url, params=params)
            data = response.json()
            
            if data.get("status") != "ok":
                return [{"error": data.get("message")}]
                
            articles = data.get("articles", [])
            results = []
            for art in articles:
                results.append({
                    "title": art.get("title"),
                    "description": art.get("description"),
                    "url": art.get("url"),
                    "source": art.get("source", {}).get("name")
                })
            return results
        except Exception as e:
            return [{"error": str(e)}]
