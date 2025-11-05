import pandas as pd

def ema_crossover_signals(prices: pd.DataFrame, short_window: int = 12, long_window: int = 26) -> pd.DataFrame:
    """
    Generate EMA crossover signals for a given price DataFrame.

    :param prices: DataFrame with a 'close' column of closing prices.
    :param short_window: The period for the short-term EMA.
    :param long_window: The period for the long-term EMA.
    :return: DataFrame with EMA columns and signal column (1 for buy, -1 for sell, 0 for hold).
    """
    df = prices.copy().reset_index(drop=True)
    df['ema_short'] = df['close'].ewm(span=short_window, adjust=False).mean()
    df['ema_long'] = df['close'].ewm(span=long_window, adjust=False).mean()
    df['signal'] = 0
    df.loc[df['ema_short'] > df['ema_long'], 'signal'] = 1
    df.loc[df['ema_short'] < df['ema_long'], 'signal'] = -1
    return df[['ema_short', 'ema_long', 'signal']]
