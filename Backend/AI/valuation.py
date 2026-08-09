def analyze_valuation(fundamental, financials):

    valuation = {}
    score = 0
    reasons = []

    pe = fundamental.get("pe")
    peg = financials.get("peg_ratio")
    pb = financials.get("price_to_book")
    growth = financials.get("revenue_growth")

    # -------------------
    # P/E
    # -------------------

    if isinstance(pe, (int, float)):

        valuation["pe"] = pe

        if pe < 15:
            score += 20
            reasons.append("Mycket lågt P/E")

        elif pe < 25:
            score += 15
            reasons.append("Rimligt P/E")

        elif pe < 35:
            score += 8
            reasons.append("Lite högt P/E")

        else:
            reasons.append("Högt P/E")

    # -------------------
    # PEG
    # -------------------

    if isinstance(peg, (int, float)):

        valuation["peg"] = peg

        if peg < 1:
            score += 20
            reasons.append("PEG under 1 (billig jämfört med tillväxt)")

        elif peg < 2:
            score += 10
            reasons.append("Acceptabel PEG")

    # -------------------
    # Price to Book
    # -------------------

    if isinstance(pb, (int, float)):

        valuation["price_to_book"] = pb

        if pb < 3:
            score += 10
            reasons.append("Lågt Price/Book")

    # -------------------
    # Tillväxt
    # -------------------

    if isinstance(growth, (int, float)):

        valuation["growth"] = growth

        if growth > 0.20:
            score += 20
            reasons.append("Mycket hög omsättningstillväxt")

        elif growth > 0.10:
            score += 10
            reasons.append("Bra omsättningstillväxt")

    # -------------------
    # Slutlig bedömning
    # -------------------

    if score >= 55:
        rating = "Undervärderad"

    elif score >= 35:
        rating = "Rimligt värderad"

    else:
        rating = "Övervärderad"

    valuation["score"] = score
    valuation["rating"] = rating
    valuation["reasons"] = reasons

    return valuation