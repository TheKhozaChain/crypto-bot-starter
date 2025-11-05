import ccxt

class Exchange:
    def __init__(self, exchange_id: str = 'binance', api_key: str | None = None, secret: str | None = None):
        """Initialize the exchange using CCXT with optional API credentials."""
        exchange_class = getattr(ccxt, exchange_id)
        self.exchange = exchange_class({
            'apiKey': api_key,
            'secret': secret,
            'enableRateLimit': True,
        })

    def get_ohlcv(self, symbol: str, timeframe: str = '1h', limit: int = 100):
        """
        Fetch historical OHLCV data for a trading pair.

        :param symbol: Trading pair symbol, e.g. 'BTC/USDT'.
        :param timeframe: Candle timeframe like '1m', '1h', '1d'.
        :param limit: Number of data points to fetch.
        :return: List of OHLCV arrays [timestamp, open, high, low, close, volume].
        """
        return self.exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
