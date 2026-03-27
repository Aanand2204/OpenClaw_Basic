import yfinance as yf
from .config import MARKET_TICKERS

def fetch_market_summary() -> str:
    """Fetches the latest prices and daily percentage changes for configured tickers."""
    summary_lines = []
    best_stock = None
    max_pct_change = float('-inf')
    
    for name, ticker in MARKET_TICKERS.items():
        try:
            stock = yf.Ticker(ticker)
            history = stock.history(period="2d")
            if len(history) >= 2:
                prev_close = history['Close'].iloc[0]
                current_price = history['Close'].iloc[1]
                pct_change = ((current_price - prev_close) / prev_close) * 100
                
                sign = "+" if pct_change >= 0 else ""
                summary_lines.append(f"- {name}: ${current_price:.2f} ({sign}{pct_change:.2f}%)")
                
                if pct_change > max_pct_change:
                    max_pct_change = pct_change
                    best_stock = name
            elif len(history) == 1:
                current_price = history['Close'].iloc[0]
                summary_lines.append(f"- {name}: ${current_price:.2f} (N/A%)")
            else:
                summary_lines.append(f"- {name}: No available data")
        except Exception as e:
            summary_lines.append(f"- {name}: Error fetching data")
            
    if not summary_lines:
        return "No market data available."
        
    result_str = "\n".join(summary_lines)
    if best_stock:
        result_str += f"\n\n🏆 Top Performer: {best_stock} with a {max_pct_change:.2f}% change."
        
    return result_str
