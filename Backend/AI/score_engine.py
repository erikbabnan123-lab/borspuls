def get_financial_score(financials):

    score = 50

    roe = financials.get("return_on_equity") or 0
    margin = financials.get("profit_margin") or 0
    debt = financials.get("debt_to_equity") or 0
    growth = financials.get("revenue_growth") or 0
    cashflow = financials.get("free_cash_flow") or 0

    if roe > 20:
        score += 15
    elif roe > 10:
        score += 8

    if margin > 20:
        score += 10
    elif margin > 10:
        score += 5

    if debt < 0.5:
        score += 10
    elif debt < 1:
        score += 5

    if growth > 20:
        score += 10
    elif growth > 10:
        score += 5

    if cashflow > 0:
        score += 5

    return max(0, min(score, 100))


def get_technical_score(technicals):

    score = 50

    price = technicals.get("current_price") or 0
    sma20 = technicals.get("sma20") or 0
    sma50 = technicals.get("sma50") or 0
    rsi = technicals.get("rsi") or 50
    macd = technicals.get("macd") or 0
    signal = technicals.get("macd_signal") or 0

    if price > sma20:
        score += 10
    else:
        score -= 10

    if price > sma50:
        score += 10
    else:
        score -= 10

    if 45 <= rsi <= 60:
        score += 10
    elif 30 <= rsi < 45:
        score += 5
    elif rsi > 70:
        score -= 10

    if macd > signal:
        score += 15
    else:
        score -= 5

    return max(0, min(score, 100))


def get_news_score(news_score):

    if news_score is None:
        return 50

    return max(0, min(round(news_score), 100))


def total_score(financials, technicals, news_score=None):

    financial = get_financial_score(financials)
    technical = get_technical_score(technicals)
    news = get_news_score(news_score)

    total = round(
        financial * 0.40 +
        technical * 0.30 +
        news * 0.30
    )

    return {
        "financial": financial,
        "technical": technical,
        "news": news,
        "total": total
    }