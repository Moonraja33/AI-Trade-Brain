import json
import os
import sys
import time
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))
from brain import analyze_market, AdvancedBrainMemory, MEMORY_FILE
import brain

def test():
    memory = AdvancedBrainMemory(MEMORY_FILE)
    memory.data["volatility_history"] = [0.005] * 20
    
    # Patch PortfolioManager
    original_pm = brain.PortfolioManager
    brain.PortfolioManager = None
    
    try:
        print("--- 🐦 Social Sentiment Simulation ---")
        # SocialListener mock returns HIGH_ACTIVITY for BTC
        data = {
            "symbol": "BTCUSDT",
            "price": 60000,
            "rsi": 45,
            "trend": "BULLISH",
            "volatility": 0.02,
            "volume_24h": 1000000,
            "timeframes": {"1m": {"trend": "BULLISH"}, "5m": {"trend": "BULLISH"}}, 
            "macro": {"dxy_trend": "BEARISH", "spx_trend": "BULLISH"},
            "correlations": {"btc_spx": 0.8, "btc_dxy": -0.8},
            "sentiment": {"fng": 60, "social_volume": "HIGH"}, # This feeds SentimentObserver, but SocialListener is separate
            "research": {"enable": True}
        }
        
        res = analyze_market(data, memory)
        print(f"Type: {res.get('type')}")
        print(f"Confidence: {res.get('confidence')}%")
        print(f"Rationale: \n{res.get('rationale')}")
        
    finally:
        brain.PortfolioManager = original_pm

if __name__ == "__main__":
    test()
