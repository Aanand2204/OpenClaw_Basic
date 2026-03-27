import asyncio
import time
import pytz
from datetime import datetime
from .bot import send_daily_update
from .config import SCHEDULE_TIME_IST

def daily_job(telegram_app):
    """Wrapper to run the async send_daily_update from the synchronous scheduler thread."""
    if telegram_app is not None:
        try:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            loop.run_until_complete(send_daily_update(telegram_app))
        except Exception as e:
            print(f"Error in daily job: {e}")
        finally:
            loop.close()

def run_scheduler(telegram_app):
    """Runs the schedule loop continuously based on IST timezone."""
    ist = pytz.timezone('Asia/Kolkata')
    
    while True:
        now_ist = datetime.now(ist)
        current_time_str = now_ist.strftime("%H:%M")
        
        if current_time_str == SCHEDULE_TIME_IST:
            print(f"Triggering scheduled update at {current_time_str} IST...")
            daily_job(telegram_app)
            # Sleep for 60 seconds to prevent multiple triggers within the same minute
            time.sleep(60) 
            
        # Check every 10 seconds
        time.sleep(10)
