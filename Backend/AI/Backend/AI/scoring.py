def calculate_score(fundamentals, financials, technicals):

    score = 0

    # P/E
    pe = fundamentals.get("pe")
    if pe:
        if 10 <= pe <= 25:
            score += 10
        elif pe <= 35:
            score += 7
        else:
            score += 3

    # ROE
    roe = financials.get("return_on_equity")
    if roe:
        if roe > 20:
            score += 15
        elif roe > 15:
            score += 10
        elif roe > 10:
            score += 5

    # Revenue Growth
    growth = financials.get("revenue_growth")
    if growth:
        if growth > 20:
            score += 15
        elif growth > 10:
            score += 10
        elif growth > 5:
            score += 5

    # Debt
    debt = financials.get("debt_to_equity")
    if debt:
        if debt < 0.5:
            score += 15
        elif debt < 1:
            score += 10
        else:
            score += 5

    # RSI
    rsi = technicals.get("rsi")
    if rsi:
        if 40 <= rsi <= 60:
            score += 10
        elif 30 <= rsi <= 70:
            score += 7

    # MACD
    macd = technicals.get("macd")
    signal = technicals.get("macd_signal")

    if macd and signal:
        if macd > signal:
            score += 10

    # SMA
    sma50 = technicals.get("sma50")
    price = technicals.get("current_price")

    if sma50 and price:
        if price > sma50:
            score += 10

    return min(score, 100)