# Trading Bot (Binance Futures Testnet)

## Overview
This is a simple Python CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.

## Features
- Supports BUY and SELL orders
- Supports MARKET and LIMIT orders
- CLI input using argparse
- Logging of API requests, responses, and errors
- Error handling with fallback mock response

## Setup
pip install -r requirements.txt

## Run Examples

MARKET Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Notes 
- Uses Binance Futures Testnet
- If API is unavailable or keys are invalid, the app falls back to mock responses

## Assumptions
- User provides correct CLI inputs
- Price is required for LIMIT orders