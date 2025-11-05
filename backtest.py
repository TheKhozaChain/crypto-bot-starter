import pandas as pd
import matplotlib.pyplot as plt
from exchange import Exchange
from signals import ema_crossover_signals


def backtest(symbol='BTC/USDT', timeframe='1d', limit=365, short_span=12, long_span=26):
    """Backtest EMA crossover strategy on historical data."""
    exchange = Exchange()
    df = exchange.get_ohlcv(symbol, timeframe=timeframe, limit=limit)
    # Ensure DataFrame has required columns
    if 'close' not in df.columns:
        raise ValueError('DataFrame from exchange must include a close column')
    df['signal'] = ema_crossover_signals(df['close'], short_span, long_span)
    # Calculate returns
    df['daily_return'] = df['close'].pct_change()
    df['strategy_return'] = df['daily_return'] * df['signal'].shift(1)
    df['cumulative_strategy_return'] = (df['strategy_return'] + 1).cumprod() - 1
    return df


if __name__ == '__main__':
    result = backtest()
    print(result[['cumulative_strategy_return']].tail())
