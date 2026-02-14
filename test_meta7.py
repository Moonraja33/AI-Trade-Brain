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
        print("--- 📰 Omni-Data Simulation ---")
        # Scenario: Tech Breakdown but News is Great? (Divergence test)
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
            "sentiment": {"fng": 60, "social_volume": "NORMAL"},
            "research": {"enable": True} # Explicitly enable (though code now runs it by default)
        }
        
        # logic: NewsAggregator returns "SEC approves..." (+3)
        # GoogleSearch returns "Regulatory concerns..." (-2)?
        # fund_score should be positive.
        
        res = analyze_market(data, memory)
        print(f"Type: {res.get('type')}")
        print(f"Confidence: {res.get('confidence')}%")
        print(f"Rationale: \n{res.get('rationale')}")
        
    finally:
        brain.PortfolioManager = original_pm

if __name__ == "__main__":
    test()
