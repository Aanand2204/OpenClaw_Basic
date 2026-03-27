import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from .config import TELEGRAM_BOT_TOKEN
from .market import fetch_market_summary
from .llm import generate_market_insight

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# In-memory storage for subscribed users
SUBSCRIBED_CHATS = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued and subscribe the user."""
    chat_id = update.effective_chat.id
    SUBSCRIBED_CHATS.add(chat_id)
    await update.message.reply_text(
        f"Hello! I am your AI Market Assistant.\n\n"
        f"You are now subscribed. I will send you daily market updates (Stocks, Gold, Silver, Oil) at 10 PM IST.\n\n"
        f"You can also use /now to get an immediate update."
    )

async def now(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Fetch and send the market update immediately on demand."""
    await update.message.reply_text("Fetching market data and generating insights... please wait ⏳")
    
    raw_data = fetch_market_summary()
    insight = generate_market_insight(raw_data)
    
    message = f"📊 *Market Update*\n\n*Raw Data:*\n{raw_data}\n\n*AI Insight:*\n{insight}"
    
    await update.message.reply_text(message, parse_mode="Markdown")

async def send_daily_update(application: Application) -> None:
    """Function to broadcast the daily update to all subscribed chats."""
    if not SUBSCRIBED_CHATS:
        logging.info("No subscribed chats to send daily update.")
        return
        
    logging.info("Fetching daily market update...")
    raw_data = fetch_market_summary()
    insight = generate_market_insight(raw_data)
    
    message = f"📊 *Daily Market Update (10 PM IST)*\n\n*Raw Data:*\n{raw_data}\n\n*AI Insight:*\n{insight}"
    
    for chat_id in SUBSCRIBED_CHATS:
        try:
            await application.bot.send_message(chat_id=chat_id, text=message, parse_mode="Markdown")
        except Exception as e:
            logging.error(f"Failed to send to {chat_id}: {e}")

def get_application() -> Application:
    """Setup and return the Telegram application instance."""
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("No TELEGRAM_BOT_TOKEN provided in .env")
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("now", now))

    return application
