# Binance Futures Testnet Trading Bot

## 1. Project Description
A simplified Python trading bot that places **MARKET** and **LIMIT** orders on the Binance Futures Testnet (USDT-M) using the Binance REST API.

The bot validates user inputs, signs authenticated API requests using HMAC-SHA256, logs API interactions, and handles errors gracefully. The system is designed to provide a robust, reliable, and secure foundation for automated interactions with the Binance trading framework.

## 2. Features
This project supports the following core features:
- **MARKET Orders**: Instant execution at current market prices.
- **LIMIT Orders**: Target-price execution supporting GTC (Good Till Cancelled).
- **BUY and SELL Sides**: Full continuous trading support.
- **CLI-Based Execution**: Interactive command-line usage utilizing `argparse`.
- **Input Validation**: Strict validation guarding against formatting, mathematical, or type-based user errors.
- **Detailed Logging**: Comprehensive tracking of API requests, responses, and execution errors.
- **Secure API Management**: Secure handling of Binance API keys via local environment variables.

## 3. Project Structure
```text
binance-futures-trading-bot/
│
├── bot/
│   ├── __init__.py        # Package initialization
│   ├── client.py          # Handles communication with Binance Futures REST API and performs request signing using HMAC-SHA256
│   ├── orders.py          # Contains logic for constructing MARKET and LIMIT order requests
│   ├── validators.py      # Validates CLI inputs such as symbol, side, order type, quantity, and price
│   └── logging_config.py  # Configures Python logging to record API activity and errors
│
├── cli.py                 # Main CLI entry point that parses arguments, validates inputs, and executes trading commands
├── logs/                  # Application logs directory
├── README.md              # Project documentation
├── requirements.txt       # Project dependencies
└── .env.example           # Example environment variable file
```

## 4. Setup Instructions
To setup the bot on your local machine, begin by cloning the repository:

```bash
git clone https://github.com/YOUR_USERNAME/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

## 5. Installing Dependencies
It is recommended to use a Python virtual environment. Install required libraries using pip:

```bash
pip install -r requirements.txt
```

## 6. Configuring Binance Testnet API Keys
This bot interacts exclusively with the Binance Testnet:
`https://testnet.binancefuture.com`

You must create dedicated **Testnet** API keys to use it.
1. Visit the [Binance Futures Testnet](https://testnet.binancefuture.com) and log in.
2. Generate a new API Key and API Secret.
3. Duplicate `.env.example` and rename it to `.env`.
4. Add your generated credentials:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

## 7. Running the Application
The bot executes directly from the command line using the `cli.py` module. 

## 8. CLI Parameters Explanation
- `--symbol`: The trading pair symbol (e.g., `BTCUSDT`).
- `--side`: Direction of the trade (`BUY` or `SELL`).
- `--order_type`: Execution style (`MARKET` or `LIMIT`).
- `--quantity`: The size/amount of the asset you wish to trade.
- `--price`: The target price for the order *(Only required for LIMIT orders)*.

## 9. Example Commands

**Place a MARKET Order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.01
```

**Place a LIMIT Order:**
```bash
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.01 --price 60000
```

## 10. Example Output

### Success Output
```text
Order Request Summary
-------------------------
Symbol:      BTCUSDT
Side:        BUY
Order Type:  MARKET
Quantity:    0.01
-------------------------

Order Response
-------------------------
Order ID:          1234567890
Status:            NEW
Executed Quantity: 0.01
Average Price:     N/A
-------------------------

Order placed successfully
```

### Failure Output
```text
Order Request Summary
-------------------------
Symbol:      BTCUSDT
Side:        SELL
Order Type:  LIMIT
Quantity:    0.01
Price:       60000.0
-------------------------

Order failed
Error: Binance API Error: Margin is insufficient (Code: -2019)
```

## 11. Logging
All runtime outputs, requests, and network activity are recorded locally.

Logs are stored in:
`logs/trading_bot.log`

The logging system comprehensively captures:
- API request details (payloads, endpoints)
- API responses (status codes, JSON bodies)
- Validation errors for bad CLI inputs
- Network errors (Timeouts, Connection resets)

## 12. Security Notes
- **Never commit your `.env` file!** API keys must not be committed to GitHub or shared publicly.
- A `.gitignore` file has been provided to ensure `.env` and `__pycache__` directories are securely ignored by Git. 
- Only `.env.example` should ever be pushed to version control.

## 13. Assumptions
- Users have Python 3.8+ installed on their local machine.
- Users have acquired valid Binance Testnet API credentials.
- An active internet connection is available to reach the Binance REST endpoints.

## 14. License
MIT License
