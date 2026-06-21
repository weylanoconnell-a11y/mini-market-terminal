"""app.py — Streamlit real-time quote terminal."""
import time
import streamlit as st

from data_connector import get_latest_quote_and_trade

st.set_page_config(page_title="Mini Market Terminal", layout="wide")
st.title("📈 Mini Market Data Terminal")

symbol = st.text_input("Ticker symbol", value="AAPL").upper().strip()
refresh = st.slider("Refresh every (seconds)", 1, 10, 2)

placeholder = st.empty()

if symbol:
    while True:
        try:
            bid, ask, last = get_latest_quote_and_trade(symbol)
            with placeholder.container():
                c1, c2, c3 = st.columns(3)
                c1.metric("Bid", f"${bid:,.2f}")
                c2.metric("Ask", f"${ask:,.2f}")
                c3.metric("Last Trade", f"${last:,.2f}")
                st.caption(f"{symbol} — refreshing every {refresh}s · "
                           f"Spread: ${ask - bid:,.2f}")
        except Exception as e:
            placeholder.error(f"Could not fetch {symbol}: {e}")
        time.sleep(refresh)
