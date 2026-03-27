import threading
from src.bot import get_application
from src.scheduler import run_scheduler
from src.config import SCHEDULE_TIME_IST

def main():
    print("Starting AI Market Telegram Bot...")
    
    try:
        telegram_app = get_application()
    except Exception as e:
        print(f"Failed to initialize bot: {e}")
        return
    
    # Start the scheduler in a dedicated background thread
    scheduler_thread = threading.Thread(
        target=run_scheduler, 
        args=(telegram_app,), 
        daemon=True
    )
    scheduler_thread.start()
    
    # Start polling telegram
    print(f"Bot is polling. Scheduled to send daily updates at {SCHEDULE_TIME_IST} IST.")
    telegram_app.run_polling()

if __name__ == "__main__":
    main()
