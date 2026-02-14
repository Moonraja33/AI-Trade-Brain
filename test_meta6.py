import json
import os
import sys
import time
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))
from brain import analyze_market, AdvancedBrainMemory, MEMORY_FILE
import brain # Needed for PM patching

def test():
    memory = AdvancedBrainMemory(MEMORY_FILE)
    
    # Pre-fill history
    memory.data["volatility_history"] = [0.005] * 20
    
    # Patch PortfolioManager to null to isolate brain logic
    original_pm = brain.PortfolioManager
    brain.PortfolioManager = None
    
    try:
        # Test 1: Global Risk-Off Scenario (High DXY Correlation, Decoupled SPX)
        print("--- 🌍 Global Risk-Off Simulation ---")
        data_risk_off = {
            "symbol": "BTCUSDT",
            "price": 65000,
            "rsi": 30,
            "trend": "BULLISH",
            "volatility": 0.02,
            "volume_24h": 2000000, # Healthy volume
            "timeframes": {"1m": {"trend": "BULLISH"}, "5m": {"trend": "BULLISH"}},
            "macro": {"dxy_trend": "BULLISH", "spx_trend": "BEARISH"}, # Bad Macro
            "correlations": {"btc_spx": -0.8, "btc_dxy": 0.9}, # Terrible correlation (BTC following DXY up?? or dumping with SPX)
                                                                 # Actually if DXY is Bullish and BTC correl is Positive, that means BTC goes up with DXY? Unusual.
                                                                 # Let's target the logic: 
                                                                 # if c_btc_dxy > 0.5: score -= 2 # Dollar Wrecking Ball
            "research": {"enable": False}
        }
        res = analyze_market(data_risk_off, memory)
        print(f"Type: {res.get('type')} | Confidence: {res.get('confidence')}%")
        print(f"Rationale: {res.get('rationale')}")

        # Test 2: Low Micro-Liquidity Scenario (Slippage Warning)
        print("\n--- 💧 Low Micro-Liquidity Simulation ---")
        data_illiquid = {
            "symbol": "BTCUSDT",
            "price": 65000,
            "rsi": 30,
            "trend": "BULLISH",
            "volatility": 0.08, # High Volatility
            "volume_24h": 10000, # Very Low Volume -> Crash Risk
            "timeframes": {"1m": {"trend": "BULLISH"}, "5m": {"trend": "BULLISH"}},
            "macro": {"dxy_trend": "BEARISH", "spx_trend": "BULLISH"}, # Good Macro
            "correlations": {"btc_spx": 0.9, "btc_dxy": -0.9}, # Perfect Correlation
            "research": {"enable": False}
        }
        res = analyze_market(data_illiquid, memory)
        print(f"Type: {res.get('type')} | Confidence: {res.get('confidence')}%")
        print(f"Rationale: {res.get('rationale')}")

    finally:
        brain.PortfolioManager = original_pm

if __name__ == "__main__":
    test()
