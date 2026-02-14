import json
import os
import sys
import time
from datetime import datetime
from unittest.mock import MagicMock, patch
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
    
    # Mock datetime to simulate Asian Session (e.g., 04:00 UTC)
    # create a mock class for datetime
    class MockDatetime(datetime):
        @classmethod
        def utcnow(cls):
            return datetime(2025, 1, 1, 4, 0, 0) # 4 AM UTC = Asian Session

    # Patch brain.datetime
    original_datetime = brain.datetime
    brain.datetime = MockDatetime
    
    try:
        print("--- 🐉 Asian Session / China Pump Simulation ---")
        data = {
            "symbol": "BTCUSDT",
            "price": 60000,
            "rsi": 45,
            "trend": "BULLISH",
            "volatility": 0.01, # Low Vol Asian Session
            "volume_24h": 1000000,
            "timeframes": {"1m": {"trend": "BULLISH"}, "5m": {"trend": "BULLISH"}}, 
            "macro": {"dxy_trend": "NEUTRAL", "spx_trend": "NEUTRAL", "hk50_trend": "BULLISH"}, # China Pump
            "correlations": {"btc_spx": 0.5, "btc_dxy": -0.5},
            "sentiment": {"fng": 50, "social_volume": "NORMAL"},
            "research": {"enable": True}
        }
        
        res = analyze_market(data, memory)
        print(f"Type: {res.get('type')}")
        print(f"Confidence: {res.get('confidence')}%")
        print(f"Rationale: \n{res.get('rationale')}")
        
    finally:
        brain.PortfolioManager = original_pm
        brain.datetime = original_datetime

if __name__ == "__main__":
    test()
