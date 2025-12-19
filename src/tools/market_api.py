import yfinance as yf
from src.adk.tool import Tool
from typing import Dict, Any

class MarketDataTool(Tool):
    def __init__(self):
        super().__init__("MarketDataTool", "Fetches market data using yfinance.")

    def execute(self, symbol: str) -> Dict[str, Any]:
        """
        Fetches basic info and recent history for a symbol.
        """
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            
            # Simple fallback if info is empty or restricted
            current_price = info.get('currentPrice') or info.get('regularMarketPrice')
            if not current_price:
                 # Try fetching history if info fails
                hist = ticker.history(period="1d")
                if not hist.empty:
                    current_price = hist['Close'].iloc[-1]
            
            return {
                "symbol": symbol,
                "price": current_price,
                "currency": info.get('currency', 'USD'),
                "sector": info.get('sector', 'N/A'),
                "longName": info.get('longName', symbol),
                "peRatio": info.get('trailingPE'),
                "error": None
            }
        except Exception as e:
            return {"error": str(e), "symbol": symbol}

class MarketHistoryTool(Tool):
    def __init__(self):
        super().__init__("MarketHistoryTool", "Fetches historical market data.")

    def execute(self, symbol: str, period: str = "1mo") -> Dict[str, Any]:
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            if hist.empty:
                return {"error": "No data found", "symbol": symbol}
            
            # Convert to simple list of dicts for LLM consumption
            data = []
            for date, row in hist.iterrows():
                data.append({
                    "date": str(date.date()),
                    "close": row['Close'],
                    "volume": row['Volume']
                })
            return {"symbol": symbol, "history": data, "error": None}
        except Exception as e:
            return {"error": str(e), "symbol": symbol}
