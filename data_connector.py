"""data_connector.py — handles Alpaca auth, historical bars, and live quote streaming."""
import os
from datetime import datetime, timedelta

from dotenv import load_dotenv
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest, StockLatestQuoteRequest, StockLatestTradeRequest
from alpaca.data.timeframe import TimeFrame
from alpaca.data.live import StockDataStream


# Load keys from .env into environment variables
load_dotenv()
API_KEY = os.getenv("ALPACA_API_KEY")
SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")

if not API_KEY or not SECRET_KEY:
    raise RuntimeError("Missing API keys. Check your .env file.")


def get_historical_bars(symbol: str, days: int = 30, timeframe: TimeFrame = TimeFrame.Minute):
    """Download `days` days of OHLCV bars for `symbol`. Returns a pandas DataFrame."""
    client = StockHistoricalDataClient(API_KEY, SECRET_KEY)
    request = StockBarsRequest(
        symbol_or_symbols=symbol,
        timeframe=timeframe,
        start=datetime.now() - timedelta(days=days),
        end=datetime.now(),
        feed="iex",
    )
    bars = client.get_stock_bars(request)
    df = bars.df
    if not df.empty:
        df = df.reset_index()
    return df


def get_latest_quote_and_trade(symbol: str):
    """Return (bid, ask, last_trade_price) using REST snapshot endpoints."""
    client = StockHistoricalDataClient(API_KEY, SECRET_KEY)
    q = client.get_stock_latest_quote(
        StockLatestQuoteRequest(symbol_or_symbols=symbol, feed="iex")
    )[symbol]
    t = client.get_stock_latest_trade(
        StockLatestTradeRequest(symbol_or_symbols=symbol, feed="iex")
    )[symbol]
    return q.bid_price, q.ask_price, t.price


def start_quote_stream(symbol: str, on_quote):
    """Stream live bid/ask quotes for `symbol`. Calls on_quote(quote) for each update."""
    stream = StockDataStream(API_KEY, SECRET_KEY, feed="iex")

    async def quote_handler(quote):
        on_quote(quote)

    stream.subscribe_quotes(quote_handler, symbol)
    stream.run()  # blocking — runs until you stop it (Ctrl+C)


# Self-Test
# if __name__ == "__main__":
    # df = get_historical_bars("AAPL", days=30)
    # print(f"Rows downloaded: {len(df)}")
    # print(df.head())
    # print(df.columns.tolist())


# During Market Hours
if __name__ == "__main__":
    def printer(q):
        print(f"{q.symbol}  bid={q.bid_price}  ask={q.ask_price}")
    start_quote_stream("AAPL", printer)
