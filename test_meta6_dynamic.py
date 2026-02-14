import json
import os
import sys
import time
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))
from workers.neuroevolution import NeuroevolutionEngine, Genome
from brain import AdvancedBrainMemory, MEMORY_FILE
from portfolio_manager import PortfolioManager

def test():
    memory = AdvancedBrainMemory(MEMORY_FILE)
    
    # Test 1: Dynamic Fitness Function (High Volatility)
    print("--- 🏋️ Dynamic Fitness Simulation ---")
    engine = NeuroevolutionEngine(memory)
    
    # Create a genome with High PnL but Low Win Rate (good for trend catching, bad for ranging)
    risky_genome = Genome()
    risky_genome.fitness = 10.0
    risky_genome.profit_factor = 3.0
    risky_genome.win_rate = 0.4 
    
    # Create a genome with Low PnL but High Win Rate (safe scalper)
    safe_genome = Genome()
    safe_genome.fitness = 5.0
    safe_genome.profit_factor = 1.2
    safe_genome.win_rate = 0.8
    
    engine.population = [risky_genome, safe_genome]
    
    # Evolve with High Volatility (Should prioritize Profit Factor -> risky_genome)
    print("Evolving with High Volatility (0.05)...")
    engine.evolve(current_volatility=0.05)
    best = engine.population[0]
    print(f"Top Genome PF: {best.profit_factor} (Should be 3.0)")
    
    # Test 2: Dynamic Position Sizing (Micro-Liquidity)
    print("\n--- ⚖️ Dynamic Sizing Simulation ---")
    pm = PortfolioManager(memory)
    balance = 10000
    risk_params = {"position_size_bias": 1.0}
    
    # Normal Liquidity
    size_normal = pm.calculate_position_size(balance, risk_params, 80, {"slippage_est": 0.001})
    print(f"Size (Normal): {size_normal}")
    
    # Low Liquidity (High Slippage)
    size_low_liq = pm.calculate_position_size(balance, risk_params, 80, {"slippage_est": 0.005})
    print(f"Size (Low Liquidity): {size_low_liq} (Should be ~half of Normal)")

if __name__ == "__main__":
    test()
