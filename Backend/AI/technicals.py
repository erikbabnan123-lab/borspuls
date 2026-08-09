import yfinance as yf
import pandas as pd


def get_technicals(symbol):
    try:
        stock = yf.Ticker(symbol)
        df = stock.history(period="6mo")

        if df.empty:
            return {"error": "Ingen kursdata hittades."}

        close = df["Close"]

        # Glidande medelvärden
        sma20 = close.rolling(20).mean()
        sma50 = close.rolling(50).mean()
        sma200 = close.rolling(200).mean()

        # RSI
        delta = close.diff()

        gain = delta.where(delta > 0, 0).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()

        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))

        # MACD
        ema12 = close.ewm(span=12, adjust=False).mean()
        ema26 = close.ewm(span=26, adjust=False).mean()

        macd = ema12 - ema26
        signal = macd.ewm(span=9, adjust=False).mean()

        return {
            "current_price": round(close.iloc[-1], 2),
            "sma20": round(sma20.iloc[-1], 2),
            "sma50": round(sma50.iloc[-1], 2),
            "sma200": round(sma200.iloc[-1], 2) if not pd.isna(sma200.iloc[-1]) else None,
            "rsi": round(rsi.iloc[-1], 2),
            "macd": round(macd.iloc[-1], 2),
            "macd_signal": round(signal.iloc[-1], 2),
            "52_week_high": round(close.max(), 2),
            "52_week_low": round(close.min(), 2)
        }

    except Exception as e:
        return {"error": str(e)}