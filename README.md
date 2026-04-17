# Binance Futures Testnet Trading Bot

## Setup

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Add API keys in `.env`

## Run

### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## Features
- Market & Limit Orders
- CLI input validation
- Logging to bot.log
- Error handling

## Assumptions
- Using Binance Futures Testnet
- Only USDT-M pairs supported