# Binance Futures Testnet Trading Bot

This is a simplified, production-ready Python command-line trading bot that places **MARKET** and **LIMIT** orders on the Binance Futures Testnet (USDT-M). It interacts directly with the Binance REST API.

## 1. Project Description

The bot allows users to seamlessly place orders on the Binance Futures Testnet without touching live funds. It wraps the Binance API, manages HTTP request signing using HMAC-SHA256, validates inputs robustly, and handles network or API limitations gracefully.

## 2. Setup Instructions

To get started, clone or download this repository to your local machine:
```bash
git clone <repository_url>
cd trading_bot
```

## 3. How to install dependencies

Ensure you have Python 3.8+ installed. It is recommended to use a virtual environment.

```bash
# Optional: Create a virtual environment
python -m venv venv
# Optional: Activate virtual environment (Windows)
venv\Scripts\activate
# Optional: Activate virtual environment (macOS/Linux)
# source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

## 4. How to configure Binance API keys

This bot uses the **Binance Testnet**. You must use keys generated specifically for the Testnet, not mainnet keys.

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com).
2. Login with your Binance account (or create a Testnet account).
3. Generate an API Key and Secret.
4. Rename `.env.example` to `.env` or create a new `.env` file in the root directory.
5. Add your keys to the `.env` file:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

## 5. How to run the CLI

Run the bot directly from your terminal using the `cli.py` script.

### CLI Parameters:
* `--symbol` (required): Example: BTCUSDT
* `--side` (required): BUY or SELL
* `--order_type` (required): MARKET or LIMIT
* `--quantity` (required): The amount you wish to trade
* `--price` (required only for LIMIT orders): The price at which you want the limit order placed

### Example Commands:

**Place a MARKET Buy Order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.01
```

**Place a LIMIT Sell Order:**
```bash
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.01 --price 60000
```

## 6. Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py        # Package initialization
│   ├── client.py          # Binance API communication and request signing
│   ├── orders.py          # Formats parameters for specific order types
│   ├── validators.py      # Input validation logic
│   └── logging_config.py  # Centralized logging setup
│
├── cli.py                 # Main CLI application entry point
├── logs/                  # Directory containing application logs
│   └── trading_bot.log
│
├── README.md              # Project documentation
├── requirements.txt       # Project dependencies
└── .env                   # Local Environment Variables (Do not commit)
```

## 7. Example Outputs

**Success Output:**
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

**Failure Output:**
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
