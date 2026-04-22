# Trading Bot

A Python-based trading bot for placing orders on Binance Futures testnet.

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py           # Binance API client configuration
│   ├── orders.py           # Order placement logic
│   ├── validators.py       # Input validation functions
│   └── logging_config.py   # Logging configuration
├── cli.py                  # Command-line interface
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup

### Prerequisites
- Python 3.7+
- Binance account with API credentials

### Installation

1. Clone the repository and navigate to the project:
```bash
cd trading_bot
```

2. Create and activate a virtual environment (if not already created):
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate      # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:

Create a `.env` file in the `venv/` directory:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

## Usage

### Command-Line Interface

Place a market order:
```bash
python cli.py BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Place a limit order:
```bash
python cli.py ETHUSDT --side SELL --type LIMIT --quantity 1.0 --price 2500
```

### Available Arguments

- `symbol` (required): Trading pair symbol (e.g., BTCUSDT, ETHUSDT)
- `--side` (required): Order side - BUY or SELL
- `--type` (required): Order type - MARKET or LIMIT
- `--quantity` (required): Order quantity (as float)
- `--price` (optional): Order price (required for LIMIT orders)

## Features

- ✅ Market and limit order support
- ✅ Binance Futures testnet integration
- ✅ Input validation
- ✅ Comprehensive logging
- ✅ CLI interface for easy order placement

## Dependencies

- `python-binance` - Binance API Python client
- `python-dotenv` - Environment variable management

## Notes

- Currently configured for Binance Futures testnet
- All trades are simulated (no real funds used)
- API credentials must be kept secure

## License

MIT
