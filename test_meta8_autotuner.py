import json
import os
import sys
import time
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))
from brain import AdvancedBrainMemory, MEMORY_FILE
from autotuner import HyperParameterTuner

def test():
    memory = AdvancedBrainMemory(MEMORY_FILE)
    
    # Inject simulated history of failing RSI trades
    outcomes = []
    for _ in range(15):
        outcomes.append({"strategy": "RSI_MeanReversion", "outcome": "LOSS", "pnl": -10})
    for _ in range(5):
        outcomes.append({"strategy": "RSI_MeanReversion", "outcome": "WIN", "pnl": 20})
        
    memory.data["outcomes"] = outcomes
    memory.data["config"] = {"rsi_oversold": 30, "rsi_overbought": 70}
    
    print(f"Initial Config: {memory.data['config']}")
    
    tuner = HyperParameterTuner(memory)
    changes = tuner.tune()
    
    print("\n--- 🔧 Self-Upgrade Report ---")
    for c in changes:
        print(c)
        
    print(f"\nFinal Config: {memory.data['config']}")
    
    if memory.data["config"]["rsi_oversold"] < 30:
        print("\n✅ SUCCESS: Auto-Tuner correctly tightened parameters.")
    else:
        print("\n❌ FAIL: Auto-Tuner did not adjust parameters.")

if __name__ == "__main__":
    test()
