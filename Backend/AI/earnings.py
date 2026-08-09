import yfinance as yf


def analyze_earnings(symbol):

    try:

        stock = yf.Ticker(symbol)

        earnings = stock.earnings_dates

        if earnings is None or earnings.empty:
            return {"error": "Ingen rapportdata hittades."}

        latest = earnings.iloc[0]

        eps_actual = latest.get("Reported EPS")
        eps_estimate = latest.get("EPS Estimate")

        if eps_actual is None or eps_estimate is None:
            return {"error": "EPS-data saknas."}

        surprise = eps_actual - eps_estimate

        if eps_estimate != 0:
            surprise_percent = round((surprise / abs(eps_estimate)) * 100, 2)
        else:
            surprise_percent = 0

        if surprise_percent >= 10:
            rating = "Mycket positiv rapport"

        elif surprise_percent >= 3:
            rating = "Positiv rapport"

        elif surprise_percent > -3:
            rating = "Neutral rapport"

        elif surprise_percent > -10:
            rating = "Negativ rapport"

        else:
            rating = "Mycket negativ rapport"

        return {

            "eps_actual": eps_actual,
            "eps_estimate": eps_estimate,
            "surprise_percent": surprise_percent,
            "rating": rating

        }

    except Exception as e:

        return {

            "error": str(e)

        }