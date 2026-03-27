from src.market import fetch_market_summary
from src.llm import generate_market_insight

def test():
    print("Fetching Market Data...")
    raw_data = fetch_market_summary()
    print("Raw Data:\n", raw_data)
    
    print("\nGenerating AI Insight with Ollama...")
    insight = generate_market_insight(raw_data)
    print("Insight:\n", insight)

if __name__ == "__main__":
    test()
