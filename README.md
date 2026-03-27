# 🚀 OpenClaw AI Market Assistant

A lightweight Telegram bot that provides daily market summaries (Stocks, Commodities, Indices) enhanced with AI insights from Ollama.

## ✨ Features
- **📊 Real-time Data**: Fetches latest prices and % changes for S&P 500, NASDAQ, Gold, Silver, Crude Oil, and major tech stocks via `yfinance`.
- **🏆 Top Performer Highlight**: Automatically identifies and highlights the best performing asset of the day.
- **🧠 AI Summaries**: Uses Ollama (e.g., `qwen2.5`) to generate professional, conversational market insights.
- **📅 Scheduled Updates**: Sends an automated report every day at **10:00 PM IST**.
- **⚡ On-demand Updates**: Use `/now` to get the latest data immediately.

## 📁 Project Structure
The project follows a clean, modular Python package structure:

```text
OpenClaw_Basic/
├── src/                # Core Application Logic
│   ├── config.py       # Tickers, Tokens, and Tuning
│   ├── market.py       # Financial data fetching (yfinance)
│   ├── llm.py          # AI Insight generation (Ollama)
│   ├── bot.py          # Telegram bot handlers & setup
│   └── scheduler.py    # Background IST-based scheduler
├── main.py             # Main entry point (Bot + Scheduler)
├── test_fetch.py       # CLI tool for testing the data pipeline
├── .env                # Environment variables (Tokens/Models)
└── requirements.txt    # Python dependencies
```

## 🛠️ Setup & Installation

1.  **Clone the Repository**:
    ```bash
    git clone <your-repo-url>
    cd OpenClaw_Basic
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**:
    Create a `.env` file in the root directory:
    ```env
    TELEGRAM_BOT_TOKEN=your_bot_token_here
    OLLAMA_MODEL=qwen2.5
    ```

4.  **Run the Bot**:
    ```bash
    python main.py
    ```

## 🧪 Testing
To test the market data fetching and AI generation without starting the bot:
```bash
python test_fetch.py
```

## 📜 How it Works
- The **Scheduler** runs in a background thread, checking the time against the configured IST schedule.
- The **Market Module** calculates percentage changes and picks the "Top Performer."
- **Ollama** receives the raw data and synthesizes it into a human-readable Telegram post.
