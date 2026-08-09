import os
import requests

FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")


def get_market_news():

    url = f"https://finnhub.io/api/v1/news?category=general&token={FINNHUB_API_KEY}"

    try:

        response = requests.get(url)
        data = response.json()

        if not data:
            return []

        news = []

        for article in data[:10]:

            news.append({
                "headline": article.get("headline"),
                "summary": article.get("summary"),
                "source": article.get("source"),
                "url": article.get("url")
            })

        return news

    except Exception as e:

        return [{
            "headline": "Fel",
            "summary": str(e),
            "source": "",
            "url": ""
        }]