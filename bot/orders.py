#ORDER LOGIC
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger
from bot.validators import InputValidator

class OrderManager:
    """Handle order placement logic"""
    
    def __init__(self, client):
        """Initialize with a Binance client"""
        self.client = client
        self.validator = InputValidator()
        logger.info("OrderManager initialized")
    
    def place_market_order(self, symbol, side, quantity):
        """Place a market order"""
        logger.info(f"Attempting to place {side} MARKET order for {quantity} {symbol}")
        
        try:
            order = self.client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            logger.info(f"Market order placed successfully: {order}")
            return self._format_order_response(order)
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing market order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing market order: {e}")
            raise
    
    def place_limit_order(self, symbol, side, quantity, price):
        """Place a limit order"""
        logger.info(f"Attempting to place {side} LIMIT order for {quantity} {symbol} at price {price}")
        
        try:
            order = self.client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'  
            )
            
            logger.info(f"Limit order placed successfully: {order}")
            return self._format_order_response(order)
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing limit order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing limit order: {e}")
            raise
    
    def _format_order_response(self, order):
        """Format order response for display"""
        return {
            'orderId': order.get('orderId'),
            'symbol': order.get('symbol'),
            'side': order.get('side'),
            'type': order.get('type'),
            'quantity': order.get('origQty'),
            'executedQty': order.get('executedQty'),
            'price': order.get('price'),
            'status': order.get('status'),
            'avgPrice': order.get('avgPrice') if 'avgPrice' in order else None
        }
    
    def place_order(self, symbol, side, order_type, quantity, price=None):
        """Main method to place orders based on type"""
        
        # Validate all inputs
        if not all([
            self.validator.validate_symbol(symbol),
            self.validator.validate_side(side),
            self.validator.validate_order_type(order_type),
            self.validator.validate_quantity(quantity),
            self.validator.validate_price(price, order_type)
        ]):
            logger.error("Order validation failed")
            raise ValueError("Invalid order parameters")
        
        if order_type.upper() == 'MARKET':
            return self.place_market_order(symbol, side.upper(), quantity)
        else:  
            if price is None:
                logger.error("Price is required for limit orders")
                raise ValueError("Price is required for limit orders")
            return self.place_limit_order(symbol, side.upper(), quantity, price)