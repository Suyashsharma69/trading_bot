#INPUT VALIDATION
from bot.logging_config import logger

class InputValidator:
    """Validate user inputs for trading"""
    
    @staticmethod
    def validate_symbol(symbol):
        """Validate trading symbol format"""
        if not symbol or not isinstance(symbol, str):
            logger.error(f"Invalid symbol: {symbol} - must be a non-empty string")
            return False
        
        if len(symbol) < 6 or not symbol.endswith('USDT'):
            logger.error(f"Invalid symbol: {symbol} - should end with USDT (e.g., BTCUSDT)")
            return False
        
        logger.info(f"Symbol validation passed for {symbol}")
        return True
    
    @staticmethod
    def validate_side(side):
        """Validate order side (BUY/SELL)"""
        valid_sides = ['BUY', 'SELL']
        if side.upper() not in valid_sides:
            logger.error(f"Invalid side: {side} - must be BUY or SELL")
            return False
        logger.info(f"Side validation passed for {side}")
        return True
    
    @staticmethod
    def validate_order_type(order_type):
        """Validate order type (MARKET/LIMIT)"""
        valid_types = ['MARKET', 'LIMIT']
        if order_type.upper() not in valid_types:
            logger.error(f"Invalid order type: {order_type} - must be MARKET or LIMIT")
            return False
        logger.info(f"Order type validation passed for {order_type}")
        return True
    
    @staticmethod
    def validate_quantity(quantity):
        """Validate quantity is positive number"""
        try:
            qty = float(quantity)
            if qty <= 0:
                logger.error(f"Invalid quantity: {quantity} - must be positive")
                return False
            logger.info(f"Quantity validation passed for {quantity}")
            return True
        except ValueError:
            logger.error(f"Invalid quantity: {quantity} - must be a number")
            return False
    
    @staticmethod
    def validate_price(price, order_type):
        """Validate price for limit orders"""
        if order_type.upper() == 'MARKET':
            return True  
        
        try:
            p = float(price)
            if p <= 0:
                logger.error(f"Invalid price: {price} - must be positive")
                return False
            logger.info(f"Price validation passed for {price}")
            return True
        except ValueError:
            logger.error(f"Invalid price: {price} - must be a number")
            return False