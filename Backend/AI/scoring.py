def calculate_score(fundamental, financials, technicals):

    score = 0
    reasons = []

    # P/E
    pe = fundamental.get("pe")
    if isinstance(pe, (int, float)):
        if pe < 20:
            score += 10
            reasons.append("Lågt P/E")
        elif pe < 30:
            score += 7
            reasons.append("Rimligt P/E")

    # Vinsttillväxt
    growth = financials.get("earnings_growth")
    if isinstance(growth, (int, float)):
        if growth > 0.20:
            score += 10
            reasons.append("Hög vinsttillväxt")
        elif growth > 0:
            score += 6
            reasons.append("Positiv vinsttillväxt")

    # Kassaflöde
    cashflow = financials.get("free_cash_flow")
    if isinstance(cashflow, (int, float)):
        if cashflow > 0:
            score += 10
            reasons.append("Positivt kassaflöde")

    # RSI
    rsi = technicals.get("rsi")
    if isinstance(rsi, (int, float)):
        if 40 <= rsi <= 60:
            score += 10
            reasons.append("Bra RSI")
        elif rsi < 30:
            score += 8
            reasons.append("Översåld aktie")

    # Skuldsättning
    debt = financials.get("debt_to_equity")
    if isinstance(debt, (int, float)):
        if debt < 1:
            score += 10
            reasons.append("Låg skuldsättning")

    return score, reasons