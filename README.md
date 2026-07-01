# Binance Futures Testnet Trading Bot

A Python command-line trading bot that places **MARKET** and **LIMIT** orders on the **Binance Futures Testnet (USDT-M)**. The project demonstrates clean software architecture, input validation, structured logging, and robust error handling.

---

## Features

- Place **MARKET** orders
- Place **LIMIT** orders
- Support for **BUY** and **SELL** orders
- Binance Futures Testnet integration
- Command-line interface using `argparse`
- Input validation before API requests
- Structured project architecture
- Comprehensive logging
- Custom exception handling
- Clean and reusable code

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── orders.py
│   ├── utils.py
│   └── validators.py
│
├── logs/
│   └── trading_bot.log
│
├── .env.example
├── .gitignore
├── cli.py
├── README.md
└── requirements.txt
```

---

## Requirements

- Python 3.10 or later
- Binance Futures Testnet account
- Binance Futures Testnet API Key
- Binance Futures Testnet Secret Key

---

## Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd trading_bot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

Example:

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_SECRET_KEY
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

> **Important:** Never commit your actual API keys to GitHub.

---

## Usage

### MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 90000
```

---

### LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000
```

---

## Example Output

### Order Request

```text
==================================================
ORDER REQUEST
==================================================
Symbol        : BTCUSDT
Side          : BUY
Order Type    : MARKET
Quantity      : 0.001
==================================================
```

### Order Response

```text
==================================================
ORDER RESPONSE
==================================================
Order ID      : 18204625934
Status        : NEW
Executed Qty  : 0.0000
Average Price : N/A
==================================================

✅ Order placed successfully!
```

---

## Logging

All API activity is recorded in:

```text
logs/trading_bot.log
```

The application logs:

- Client initialization
- API requests
- API responses
- Order details
- Execution time
- Network errors
- Binance API errors
- Unexpected exceptions

---

## Error Handling

The application validates user input and gracefully handles errors such as:

- Invalid trading symbol
- Invalid order side
- Invalid order type
- Invalid quantity
- Missing price for LIMIT orders
- Binance API errors
- Network failures
- Unexpected runtime exceptions

---

## Technologies Used

- Python 3
- python-binance
- python-dotenv
- argparse
- logging

---

## Assumptions

- The user has a Binance Futures Testnet account.
- Valid Testnet API credentials are configured in the `.env` file.
- The account has sufficient Testnet balance for placing orders.

---

## Future Improvements

- Stop-Limit order support
- Order cancellation
- Order status tracking
- Take Profit / Stop Loss orders
- Better CLI user experience
- Unit tests
- Docker support

---

## Author

**Ponnam Sathwik Goud**

Bachelor of Technology (Computer Science & Engineering)  
SR University

---

## License

This project was developed as part of a Python Developer technical assessment.