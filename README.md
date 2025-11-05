# Crypto Bot Starter

This repository provides a simple starting point for building a cryptocurrency trading bot in Python 3.11. It includes a CCXT integration for exchange access, a minimal exponential moving average (EMA) crossover strategy, and a basic backtesting script.

## Requirements

- Python 3.11 or newer
- Pip

Install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # for Linux/macOS; on Windows use venv\Scripts\activate
pip install -r requirements.txt
```

## File Overview

- `exchange.py` – wraps the [CCXT](https://github.com/ccxt/ccxt) library and provides a simple interface for fetching historical price data.
- `signals.py` – implements an EMA crossover signal generator that returns buy (+1), sell (-1), or hold (0) signals based on short-term and long-term exponential moving averages.
- `backtest.py` – runs a basic backtest on the EMA strategy using historical data from the exchange wrapper and prints the cumulative returns.

## Running the Backtest

To run a quick backtest of the EMA crossover strategy on Binance’s BTC/USDT pair:

```bash
python backtest.py
```

The script fetches historical daily prices (default 365 days), applies the EMA strategy, and prints the trailing cumulative return.

## Roadmap

Below are some ideas for expanding this starter project:

- Add CLI arguments to configure the trading pair, timeframe, and EMA periods.
- Implement additional strategies (e.g., RSI, MACD, Bollinger Bands).
- Enhance the backtester with performance metrics such as Sharpe ratio, drawdown, and visualization of equity curves.
- Integrate order execution for live trading (paper trading first) with proper risk management.
- Support asynchronous data retrieval and multi-exchange backtesting.
