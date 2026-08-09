from openai import OpenAI
from dotenv import load_dotenv
import json
import re

load_dotenv()

from ai_prompt import create_prompt
from market_news import get_market_news
from market_brain import analyze_market_news

client = OpenAI()


def extract_json(text):
    text = text.strip()

    if not text:
        raise ValueError("OpenAI returnerade ett tomt svar.")

    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

    return json.loads(text)


def analyze_stock(info):

    print("STEP 1 - Hämtar marknadsnyheter")

    try:
        market_news = get_market_news()
    except Exception as e:
        return {
            "success": False,
            "error": f"Fel vid hämtning av marknadsnyheter: {e}"
        }

    market_summary = []
    news_scores = []

    print(f"STEP 2 - {len(market_news)} nyheter")

    for i, article in enumerate(market_news):

        print(f"Analyserar nyhet {i + 1}/{len(market_news)}")

        try:
            headline = article.get("headline", "")
            summary = article.get("summary", "")
            source = article.get("source", "")

            result = analyze_market_news(
                headline + " " + summary
            )

            importance = result.get("importance_score", 0)

            if importance <= 10:
                normalized_importance = importance * 10
            else:
                normalized_importance = importance

            normalized_importance = max(
                0,
                min(normalized_importance, 100)
            )

            news_scores.append(normalized_importance)

            market_summary.append(f"""
Nyhet:
{headline}

Källa:
{source}

Viktighet:
{normalized_importance}/100

Nivå:
{result.get("level", "")}

Nyckelord:
{", ".join(result.get("matched_keywords", []))}

Sammanfattning:
{summary}

==========================
""")

        except Exception as e:
            print(f"Fel vid nyhet {i + 1}: {e}")

    if news_scores:
        news_score = round(
            sum(news_scores) / len(news_scores)
        )
    else:
        news_score = 50

    full_info = info + f"""

==========================
MARKNADSLÄGE
==========================

Nyhetsscore:
{news_score}/100

{"".join(market_summary)}
"""

    print("STEP 3 - Skapar prompt")

    try:
        prompt = create_prompt(full_info)
    except Exception as e:
        return {
            "success": False,
            "error": f"Fel när prompt skapades: {e}",
            "news_score": news_score
        }

    print("STEP 4 - Skickar till OpenAI")

    try:
        response = client.responses.create(
            model="gpt-5",
            input=prompt,
            timeout=60
        )
    except Exception as e:
        return {
            "success": False,
            "error": f"OpenAI-fel: {e}",
            "news_score": news_score
        }

    print("STEP 5 - Fick svar")

    raw = response.output_text

    print("STEP 5A - OpenAI svar mottaget")
    print(f"STEP 5B - Svarslängd: {len(raw)} tecken")

    if not raw:
        return {
            "success": False,
            "error": "OpenAI returnerade ett tomt svar.",
            "news_score": news_score
        }

    try:

        result = extract_json(raw)

        if not isinstance(result, dict):
            return {
                "success": False,
                "error": "OpenAI-svaret var inte ett JSON-objekt.",
                "news_score": news_score,
                "raw_response": raw
            }

        result["success"] = True

        # Vår egen nyhetsscore
        result["news_score"] = news_score

        print("STEP 6 - JSON lyckades")

        return result

    except Exception as e:

        print("STEP 6 - JSON misslyckades")
        print(f"JSON-FEL: {e}")

        return {
            "success": True,
            "structured": False,
            "news_score": news_score,
            "analysis": raw
        }