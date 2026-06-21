"""historical_viewer.py — download historical bars and plot OHLCV."""
import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.dates import date2num

from data_connector import get_historical_bars
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit


def plot_ohlcv(symbol: str = "AAPL", days: int = 30):
    df = get_historical_bars(
        symbol, days=days, timeframe=TimeFrame(5, TimeFrameUnit.Minute))
    if df.empty:
        print("No data returned.")
        return

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(14, 8), sharex=True,
        gridspec_kw={"height_ratios": [3, 1]}
    )

    # --- Price panel: high-low wicks colored green (up) / red (down) ---
    t = date2num(df["timestamp"])
    for i in range(len(df)):
        color = "green" if df["close"].iloc[i] >= df["open"].iloc[i] else "red"
        ax1.plot([t[i], t[i]], [df["low"].iloc[i], df["high"].iloc[i]],
                 color=color, linewidth=0.6)
    ax1.plot(t, df["close"], color="black", linewidth=0.8, label="Close")
    ax1.set_title(f"{symbol} — OHLCV (last {days} days, 5-min bars)")
    ax1.set_ylabel("Price ($)")
    ax1.legend(loc="upper left")
    ax1.grid(alpha=0.3)

    # --- Volume panel ---
    ax2.bar(t, df["volume"], width=0.0005, color="steelblue")
    ax2.set_ylabel("Volume")
    ax2.grid(alpha=0.3)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))

    plt.tight_layout()
    os.makedirs("screenshots", exist_ok=True)
    plt.savefig("screenshots/historical_chart.png", dpi=120)
    plt.show()


if __name__ == "__main__":
    plot_ohlcv("AAPL", days=30)
