# Binance Futures Trading Bot

A Python trading bot for Binance Futures Testnet that can place market and limit orders.

## Features

- Place MARKET and LIMIT orders on Binance Futures Testnet
- Support both BUY and SELL sides
- Clean CLI interface with validation
- Comprehensive logging
- Error handling for API errors and invalid inputs
- Interactive mode for guided order placement

## Prerequisites

- Python 3.8+
- Binance Futures Testnet account
- API credentials from testnet.binancefuture.com

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/trading_bot.git
cd trading_bot

2.Install dependencies:
pip install -r requirements.txt

3.Set up API credentials
Create a .env file in the root directory:
BINANCE_TESTNET_API_KEY=your_api_key_here
BINANCE_TESTNET_API_SECRET=your_api_secret_here

4.Verify connection:
python cli.py test-connection

5.Place a MARKET Order:
python cli.py place-order BTCUSDT BUY MARKET 0.01

6.Place a LIMIT Order:
python cli.py place-order BTCUSDT SELL LIMIT 0.01 --price 50000

7.Interactive Mode:
python cli.py interactive

8.Log Files
The application creates detailed log files for every session. Below are sample log entries from actual market and limit orders.

