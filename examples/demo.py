"""Demo for mimo-market-researcher."""
import asyncio, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from core.engine import MarketResearchEngine

async def main():
    engine = MarketResearchEngine()
    print("🔍 Market Research Demo\n")
    result = await engine.analyze_market("AI fitness tracker", "HealthTech")
    print("Market Analysis:", result)

if __name__ == "__main__":
    asyncio.run(main())
