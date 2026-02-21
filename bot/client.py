#BINANCE CONNECTION
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger
import os
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    
    def __init__(self):
        """Initialize the client with testnet credentials"""
        self.api_key = os.getenv('BINANCE_TESTNET_API_KEY')
        self.api_secret = os.getenv('BINANCE_TESTNET_API_SECRET')
        
        if not self.api_key or not self.api_secret:
            error_msg = "API keys not found. Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET in .env file"
            logger.error(error_msg)
            raise ValueError(error_msg)
        
        self.client = Client(
            self.api_key, 
            self.api_secret,
            testnet=True, 
        )
        
        self.client.FUTURES_URL = 'https://testnet.binancefuture.com'
        
        logger.info("Binance Futures Testnet client initialized successfully")
        
        self.test_connection()
    
    def test_connection(self):
        """Test if we can connect to Binance"""
        try:
            server_time = self.client.futures_time()
            logger.info(f"Successfully connected to Binance Testnet. Server time: {server_time}")
            return True
        except Exception as e:
            logger.error(f"Failed to connect to Binance Testnet: {e}")
            raise
    
    def get_account_info(self):
        """Get futures account information"""
        try:
            account = self.client.futures_account()
            logger.info("Successfully retrieved account information")
            return account
        except BinanceAPIException as e:
            logger.error(f"Binance API error getting account info: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error getting account info: {e}")
            raise
    
    def get_symbol_info(self, symbol):
        """Get information about a trading symbol"""
        try:
            info = self.client.futures_exchange_info()
            for symbol_info in info['symbols']:
                if symbol_info['symbol'] == symbol:
                    logger.info(f"Found information for symbol {symbol}")
                    return symbol_info
            logger.warning(f"Symbol {symbol} not found")
            return None
        except Exception as e:
            logger.error(f"Error getting symbol info for {symbol}: {e}")
            raise