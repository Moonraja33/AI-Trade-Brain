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
    
    # Pre-fill history
    memory.data["volatility_history"] = [0.005] * 20
    
    # Patch PortfolioManager
    original_pm = brain.PortfolioManager
    brain.PortfolioManager = None
    
    try:
        # Scenario: "Blood int he Streets"
        # Price Crashed (RSI 20)
        # Global Risk Off (DXY Up)
        # Liquidity Dried Up (Low Vol/Vol Ratio)
        # Sentiment: Extreme Fear
        print("--- 🧠 Global Brain Simulation: Blood in the Streets ---")
        data_crash = {
            "symbol": "BTCUSDT",
            "price": 55000,
            "rsi": 20, # Oversold
            "trend": "BEARISH", # Trend is down
            "volatility": 0.06, # High Vol
            "volume_24h": 400000, # Low Volume (Panic selling dried up?) or just illiquid
            "timeframes": {"1m": {"trend": "BEARISH"}, "5m": {"trend": "BEARISH"}}, # Aligned Bearish
            "macro": {"dxy_trend": "BULLISH", "spx_trend": "BEARISH"}, # Risk Off
            "correlations": {"btc_spx": 0.9, "btc_dxy": -0.9}, # Standard correlation
            "sentiment": {"fng": 10, "social_volume": "HIGH"}, # Extreme Fear
            "research": {"enable": False}
        }
        
        # We expect the Brain to be CAUTIOUS but potentially spot the Contrarian Angle via Sentiment
        res = analyze_market(data_crash, memory)
        print(f"Type: {res.get('type')}")
        print(f"Confidence: {res.get('confidence')}%")
        print(f"Rationale: \n{res.get('rationale')}")

    finally:
        brain.PortfolioManager = original_pm

if __name__ == "__main__":
    test()
