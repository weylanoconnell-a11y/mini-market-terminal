# 📈 Mini Market Data Terminal

## Features

- **Alpaca authentication** with API keys loaded securely from environment variables (`.env`)
- **Historical OHLCV data** - downloads 30+ days of 5-minute bars for any symbol
- **Historical chart** - price (with high/low wicks + close line) and volume, rendered with matplotlib
- **Real-time quote streaming** - live bid/ask quotes over Alpaca's websocket feed
- **Live quote UI** - a Streamlit app where you type a ticker and watch Bid / Ask / Last Trade update automatically

## Project structure

```
mini-market-terminal/
├── .env                  # API keys (not committed)
├── .gitignore
├── requirements.txt
├── README.md
├── data_connector.py     # Auth, historical bars, live quote streaming, snapshots
├── historical_viewer.py  # Downloads bars and plots OHLCV chart
├── app.py                # Streamlit real-time quote UI
└── screenshots/          # UI and chart images
```

## Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR_USERNAME/mini-market-terminal.git
   cd mini-market-terminal
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root with your Alpaca paper-trading keys:

   ```
   ALPACA_API_KEY=your_key_id_here
   ALPACA_SECRET_KEY=your_secret_key_here
   ```

   (Get free paper-trading keys at <https://alpaca.markets> - use the Paper Trading dashboard.)

## Usage

**View the historical chart:**

```bash
python historical_viewer.py
```

**Run the real-time quote UI:**

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal (usually <http://localhost:8501>), type a ticker (AAPL, TSLA, MSFT, ...), and watch the quotes update.

**Test the live websocket stream** (during US market hours, Mon–Fri 9:30am–4:00pm ET):
In `data_connector.py`, comment out the historical self-test block and uncomment the streaming test block, then run:

```bash
python data_connector.py
```

## Screenshots

### Real-time quote UI

![UI](screenshots/ui.png)

### Historical OHLCV chart

![Chart](screenshots/historical_chart.png)

## Notes

- Free Alpaca accounts use the **IEX** data feed (set throughout the code), which is sufficient for this project.
- All trading is on Alpaca's **paper** (simulated) environment - no real money is involved.

## Tech stack

Python · alpaca-py · pandas · matplotlib · streamlit · python-dotenv
