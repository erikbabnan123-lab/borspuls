import requests


MARKET_KEYWORDS = {

    "interest rate": 10,
    "fed": 10,
    "federal reserve": 10,
    "inflation": 9,
    "cpi": 9,
    "ppi": 8,
    "unemployment": 8,
    "recession": 10,
    "war": 10,
    "iran": 10,
    "israel": 10,
    "china": 9,
    "taiwan": 9,
    "trump": 8,
    "tariff": 9,
    "oil": 8,
    "opec": 8,
    "bankruptcy": 9,
    "earnings": 6,
    "guidance": 7,
    "ai": 5,
    "nvidia": 5

}


def analyze_market_news(news):

    text = news.lower()

    score = 0
    matched = []

    for keyword, weight in MARKET_KEYWORDS.items():

        if keyword in text:

            score += weight
            matched.append(keyword)

    if score >= 40:

        level = "🚨 Marknadslarm"

    elif score >= 20:

        level = "🔴 Mycket viktigt"

    elif score >= 10:

        level = "🟠 Viktigt"

    else:

        level = "🟢 Låg påverkan"

    return {

        "importance_score": score,
        "level": level,
        "matched_keywords": matched

    }