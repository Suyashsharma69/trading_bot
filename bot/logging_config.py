#LOGGING SETUP
import logging
import os
from datetime import datetime

def setup_logging():
   
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    log_file = f'logs/trading_bot_{timestamp}.log'
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()  
        ]
    )
    
    logger = logging.getLogger('TradingBot')
    logger.info(f"Logging initialized. Log file: {log_file}")
    
    return logger

logger = setup_logging()