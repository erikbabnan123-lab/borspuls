POSITIVE_WORDS = [
    "beats",
    "record",
    "growth",
    "profit",
    "strong",
    "approval",
    "partnership",
    "contract",
    "expansion",
    "buyback",
    "upgrade",
    "surge",
    "raised guidance",
    "acquisition"
]

NEGATIVE_WORDS = [
    "miss",
    "loss",
    "lawsuit",
    "fraud",
    "downgrade",
    "bankruptcy",
    "recall",
    "decline",
    "weak",
    "fall",
    "cuts guidance",
    "investigation",
    "selloff"
]


def analyze_news(news_text):

    score = 0
    positives = []
    negatives = []

    text = news_text.lower()

    for word in POSITIVE_WORDS:
        if word in text:
            score += 1
            positives.append(word)

    for word in NEGATIVE_WORDS:
        if word in text:
            score -= 1
            negatives.append(word)

    if score >= 3:
        sentiment = "Mycket positiv"

    elif score > 0:
        sentiment = "Positiv"

    elif score == 0:
        sentiment = "Neutral"

    elif score > -3:
        sentiment = "Negativ"

    else:
        sentiment = "Mycket negativ"

    impact = min(abs(score) * 2, 10)

    return {
        "sentiment": sentiment,
        "impact": impact,
        "positive_hits": positives,
        "negative_hits": negatives
    }