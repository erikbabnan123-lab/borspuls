import yfinance as yf


def get_fundamentals(symbol):
    try:
        stock = yf.Ticker(symbol)
        info = stock.info

        return {
            "company": info.get("longName", "Okänd"),
            "sector": info.get("sector", "Okänd"),
            "industry": info.get("industry", "Okänd"),
            "market_cap": info.get("marketCap", "Okänd"),
            "pe": info.get("trailingPE", "Okänd"),
            "forward_pe": info.get("forwardPE", "Okänd"),
            "eps": info.get("trailingEps", "Okänd"),
            "beta": info.get("beta", "Okänd"),
            "dividend_yield": info.get("dividendYield", "Okänd"),
            "employees": info.get("fullTimeEmployees", "Okänd"),
            "country": info.get("country", "Okänd"),
            "website": info.get("website", "Okänd"),
            "fifty_two_week_high": info.get("fiftyTwoWeekHigh", "Okänd"),
            "fifty_two_week_low": info.get("fiftyTwoWeekLow", "Okänd"),
            "current_price": info.get("currentPrice", "Okänd"),
            "target_mean_price": info.get("targetMeanPrice", "Okänd"),
            "recommendation": info.get("recommendationKey", "Okänd"),
        }

    except Exception as e:
        return {
            "error": str(e)
        }