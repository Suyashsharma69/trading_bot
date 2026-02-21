# cli.py
#!/usr/bin/env python3
"""
Trading Bot CLI for Binance Futures Testnet
"""

import argparse
import sys
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.logging_config import logger
from bot.validators import InputValidator

def print_colored(text, color="white", bold=False):
    """Simple colored printing without rich (to avoid dependencies)"""
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "cyan": "\033[96m",
        "white": "\033[97m",
        "bold": "\033[1m",
        "reset": "\033[0m"
    }
    
    prefix = ""
    if bold:
        prefix += colors["bold"]
    if color in colors:
        prefix += colors[color]
    
    print(f"{prefix}{text}{colors['reset']}")

def print_order_summary(params):
    """Print a summary of the order request"""
    print_colored("\n📋 Order Request Summary", "cyan", bold=True)
    print_colored("=" * 40, "cyan")
    for key, value in params.items():
        print(f"{key:15}: {value}")
    print()

def print_order_response(response):
    """Print the order response details"""
    if response.get('status') in ['FILLED', 'NEW']:
        print_colored("\n✅ Order Placed Successfully!", "green", bold=True)
        print_colored("=" * 40, "green")
        print(f"Order ID    : {response['orderId']}")
        print(f"Symbol      : {response['symbol']}")
        print(f"Side        : {response['side']}")
        print(f"Type        : {response['type']}")
        print(f"Quantity    : {response['quantity']}")
        print(f"Executed    : {response['executedQty']}")
        print(f"Status      : {response['status']}")
        if response.get('avgPrice'):
            print(f"Avg Price   : {response['avgPrice']}")
    else:
        print_colored(f"\n⚠ Order Status: {response['status']}", "yellow", bold=True)
        print(f"Order ID: {response['orderId']}")
    
    print()

def print_error(message):
    """Print error message"""
    print_colored(f"\n❌ Error: {message}", "red", bold=True)
    print()

def place_order(args):
    """Handle order placement"""
    
    print_colored("🚀 Binance Futures Trading Bot", "blue", bold=True)
    print_colored("=" * 40, "blue")
    
    # Validate inputs
    validator = InputValidator()
    
    if not validator.validate_symbol(args.symbol):
        print_error(f"Invalid symbol: {args.symbol}")
        return False
    
    if not validator.validate_side(args.side):
        print_error(f"Invalid side: {args.side}. Must be BUY or SELL")
        return False
    
    if not validator.validate_order_type(args.type):
        print_error(f"Invalid order type: {args.type}. Must be MARKET or LIMIT")
        return False
    
    if not validator.validate_quantity(args.quantity):
        print_error(f"Invalid quantity: {args.quantity}. Must be positive number")
        return False
    
    if args.type.upper() == 'LIMIT' and not validator.validate_price(args.price, args.type):
        print_error(f"Invalid price: {args.price}. Must be positive number for LIMIT orders")
        return False
    
    # Show order summary
    order_params = {
        "Symbol": args.symbol.upper(),
        "Side": args.side.upper(),
        "Type": args.type.upper(),
        "Quantity": args.quantity,
    }
    if args.price:
        order_params["Price"] = args.price
    
    print_order_summary(order_params)
    
    # Ask for confirmation
    try:
        confirm = input("Do you want to proceed with this order? (y/N): ").lower()
        if confirm != 'y':
            print_colored("Order cancelled by user", "yellow")
            logger.info("Order cancelled by user")
            return False
    except KeyboardInterrupt:
        print_colored("\nOrder cancelled by user", "yellow")
        return False
    
    try:
        # Initialize client and order manager
        print_colored("Initializing connection to Binance Testnet...", "cyan")
        client = BinanceFuturesClient()
        order_manager = OrderManager(client)
        
        # Place the order
        print_colored("Placing order...", "cyan")
        response = order_manager.place_order(
            symbol=args.symbol.upper(),
            side=args.side.upper(),
            order_type=args.type.upper(),
            quantity=args.quantity,
            price=args.price
        )
        
        # Show response
        print_order_response(response)
        logger.info(f"Order completed successfully: {response}")
        return True
        
    except ValueError as e:
        print_error(str(e))
        logger.error(f"Validation error: {e}")
        return False
    except Exception as e:
        print_error(str(e))
        logger.error(f"Unexpected error: {e}")
        return False

def test_connection(args):
    """Test connection to Binance Testnet"""
    print_colored("🔌 Testing Connection to Binance Testnet", "blue", bold=True)
    print_colored("=" * 40, "blue")
    
    try:
        client = BinanceFuturesClient()
        
        # Get account info
        account = client.get_account_info()
        
        print_colored("\n✓ Successfully connected to Binance Testnet!", "green", bold=True)
        print(f"Total Wallet Balance: {account.get('totalWalletBalance')} USDT")
        print(f"Available Balance   : {account.get('availableBalance')} USDT")
        print()
        
        return True
        
    except Exception as e:
        print_error(f"Connection failed: {e}")
        return False

def interactive_mode(args):
    """Run in interactive mode"""
    print_colored("🚀 Binance Futures Trading Bot - Interactive Mode", "blue", bold=True)
    print_colored("=" * 40, "blue")
    print()
    
    try:
        # Get symbol
        symbol = input("Enter trading pair (e.g., BTCUSDT): ").strip()
        
        # Get side
        while True:
            side = input("Enter side (BUY/SELL): ").strip().upper()
            if side in ['BUY', 'SELL']:
                break
            print_colored("Invalid side. Please enter BUY or SELL", "red")
        
        # Get order type
        while True:
            order_type = input("Enter order type (MARKET/LIMIT): ").strip().upper()
            if order_type in ['MARKET', 'LIMIT']:
                break
            print_colored("Invalid type. Please enter MARKET or LIMIT", "red")
        
        # Get quantity
        while True:
            try:
                quantity = float(input("Enter quantity: ").strip())
                if quantity > 0:
                    break
                print_colored("Quantity must be positive", "red")
            except ValueError:
                print_colored("Please enter a valid number", "red")
        
        # Get price if limit order
        price = None
        if order_type == 'LIMIT':
            while True:
                try:
                    price = float(input("Enter price: ").strip())
                    if price > 0:
                        break
                    print_colored("Price must be positive", "red")
                except ValueError:
                    print_colored("Please enter a valid number", "red")
        
        # Create args object
        class Args:
            pass
        
        cmd_args = Args()
        cmd_args.symbol = symbol
        cmd_args.side = side
        cmd_args.type = order_type
        cmd_args.quantity = quantity
        cmd_args.price = price
        
        # Place the order
        return place_order(cmd_args)
        
    except KeyboardInterrupt:
        print_colored("\nInteractive mode cancelled", "yellow")
        return False
    except Exception as e:
        print_error(f"Interactive mode error: {e}")
        return False

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Trading Bot for Binance Futures Testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py place-order BTCUSDT BUY MARKET 0.001
  python cli.py place-order BTCUSDT SELL LIMIT 0.001 --price 50000
  python cli.py test-connection
  python cli.py interactive
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Place order command
    place_parser = subparsers.add_parser("place-order", help="Place an order")
    place_parser.add_argument("symbol", help="Trading pair (e.g., BTCUSDT)")
    place_parser.add_argument("side", choices=["BUY", "SELL"], help="BUY or SELL")
    place_parser.add_argument("type", choices=["MARKET", "LIMIT"], help="MARKET or LIMIT")
    place_parser.add_argument("quantity", type=float, help="Quantity to trade")
    place_parser.add_argument("--price", type=float, help="Price for LIMIT orders (required for LIMIT)")
    
    # Test connection command
    subparsers.add_parser("test-connection", help="Test connection to Binance Testnet")
    
    # Interactive mode command
    subparsers.add_parser("interactive", help="Run in interactive mode")
    
    args = parser.parse_args()
    
    if args.command == "place-order":
        success = place_order(args)
        sys.exit(0 if success else 1)
    elif args.command == "test-connection":
        success = test_connection(args)
        sys.exit(0 if success else 1)
    elif args.command == "interactive":
        success = interactive_mode(args)
        sys.exit(0 if success else 1)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()