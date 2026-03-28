# Trading Bot (Binance Futures Testnet - Mock)

##  Overview

This is a Python-based CLI trading bot that simulates placing MARKET and LIMIT orders on Binance Futures Testnet.
The project demonstrates clean architecture, logging, error handling, and CLI-based interaction.

---

##  Features

* Place MARKET orders (BUY/SELL)
* Place LIMIT orders (BUY/SELL)
* Command-line interface using argparse
* Input validation
* Logging of requests, responses, and errors
* Clean modular structure

---

##  Tech Stack

* Python 3.x
* argparse
* logging

---

##  Project Structure

```
trading_bot/
 ├── bot/
 │   ├── __init__.py
 │   ├── client.py
 │   ├── orders.py
 │   ├── validators.py
 │   ├── logging_config.py
 │
 ├── cli.py
 ├── requirements.txt
 ├── README.md
```

---

##  Setup Instructions

1. Clone the repository or download the ZIP
2. Navigate to project folder:

```
cd trading_bot
```

3. Install dependencies:

```
pip install -r requirements.txt
```

---

##  Usage

### MARKET Order:

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### LIMIT Order:

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
```

---

##  Logs

All requests, responses, and errors are logged in:

```
bot.log
```

---

##  Note

* This implementation uses a mock approach instead of real Binance API due to access limitations.
* The structure is designed to easily integrate real API calls.

---

## Example Output

* Order ID
* Status
* Executed Quantity
* Price details

---

##  Assumptions

* Binance API interaction is simulated
* Focus is on structure, logging, and CLI functionality
