def get_level(score):
    if score >= 70:
        return "BRA"
    elif score >= 50:
        return "MEDEL"
    else:
        return "SVAG"


def get_level_emoji(score):
    if score >= 70:
        return "🟢"
    elif score >= 50:
        return "🟡"
    else:
        return "🔴"


def get_valuation_label(financials):
    pe = financials.get("pe")

    if pe is None:
        return "OKÄND"

    try:
        pe = float(pe)
    except (TypeError, ValueError):
        return "OKÄND"

    if pe < 15:
        return "BILLIG"
    elif pe < 25:
        return "RIMLIG"
    elif pe < 50:
        return "DYR"
    else:
        return "MYCKET DYR"


def build_frontend_result(
    symbol,
    fundamental,
    financials,
    technicals,
    analysis,
    scores
):
    fundamental_score = scores["financial"]
    technical_score = scores["technical"]
    news_score = scores["news"]
    total_score = scores["total"]

    valuation = get_valuation_label(fundamental)

    result = {
        "success": True,

        "ticker": symbol,

        "score": total_score,

        "recommendation": analysis.get(
            "recommendation",
            "BEHÅLL"
        ),

        "risk": analysis.get(
            "risk",
            "MEDEL"
        ),

        "simple": {
            "company_health": {
                "score": fundamental_score,
                "level": get_level(fundamental_score),
                "emoji": get_level_emoji(fundamental_score),
                "title": "Hur mår företaget?",
                "explanation": analysis.get(
                    "summary",
                    ""
                )
            },

            "stock_trend": {
                "score": technical_score,
                "level": get_level(technical_score),
                "emoji": get_level_emoji(technical_score),
                "title": "Hur går aktien?",
                "explanation": analysis.get(
                    "short_term",
                    ""
                )
            },

            "news": {
                "score": news_score,
                "level": get_level(news_score),
                "emoji": get_level_emoji(news_score),
                "title": "Vad händer just nu?",
                "explanation": (
                    "Nyhetsläget är "
                    + get_level(news_score).lower()
                    + ". "
                    + analysis.get(
                        "summary",
                        ""
                    )
                )
            },

            "valuation": {
                "title": "Är aktien dyr?",
                "level": valuation,
                "emoji": (
                    "🟢"
                    if valuation == "BILLIG"
                    else "🟡"
                    if valuation == "RIMLIG"
                    else "🔴"
                ),
                "explanation": (
                    f"P/E är "
                    f"{fundamental.get('pe')}. "
                    f"Börspuls bedömer värderingen "
                    f"som {valuation.lower()}."
                )
            },

            "conclusion": {
                "score": total_score,
                "recommendation": analysis.get(
                    "recommendation",
                    "BEHÅLL"
                ),
                "risk": analysis.get(
                    "risk",
                    "MEDEL"
                ),
                "explanation": analysis.get(
                    "why",
                    ""
                )
            }
        },

        "advanced": {
            "scores": {
                "fundamental": fundamental_score,
                "technical": technical_score,
                "news": news_score,
                "total": total_score
            },

            "fundamental": {
                "market_cap": fundamental.get(
                    "market_cap"
                ),

                "pe": fundamental.get(
                    "pe"
                ),

                "forward_pe": fundamental.get(
                    "forward_pe"
                ),

                "eps": fundamental.get(
                    "eps"
                ),

                "beta": fundamental.get(
                    "beta"
                ),

                "revenue_growth": financials.get(
                    "revenue_growth"
                ),

                "earnings_growth": financials.get(
                    "earnings_growth"
                ),

                "profit_margin": financials.get(
                    "profit_margin"
                ),

                "gross_margin": financials.get(
                    "gross_margin"
                ),

                "operating_margin": financials.get(
                    "operating_margin"
                ),

                "roe": financials.get(
                    "return_on_equity"
                ),

                "roa": financials.get(
                    "return_on_assets"
                ),

                "peg": financials.get(
                    "peg_ratio"
                ),

                "price_to_book": financials.get(
                    "price_to_book"
                ),

                "ev_ebitda": financials.get(
                    "enterprise_to_ebitda"
                ),

                "free_cash_flow": financials.get(
                    "free_cash_flow"
                ),

                "total_cash": financials.get(
                    "total_cash"
                ),

                "total_debt": financials.get(
                    "total_debt"
                )
            },

            "technical": {
                "current_price": technicals.get(
                    "current_price"
                ),

                "sma20": technicals.get(
                    "sma20"
                ),

                "sma50": technicals.get(
                    "sma50"
                ),

                "sma200": technicals.get(
                    "sma200"
                ),

                "rsi": technicals.get(
                    "rsi"
                ),

                "macd": technicals.get(
                    "macd"
                ),

                "macd_signal": technicals.get(
                    "macd_signal"
                )
            },

            "ai": {
                "summary": analysis.get(
                    "summary",
                    ""
                ),

                "why": analysis.get(
                    "why",
                    ""
                ),

                "strengths": analysis.get(
                    "strengths",
                    []
                ),

                "weaknesses": analysis.get(
                    "weaknesses",
                    []
                ),

                "risks": analysis.get(
                    "risks",
                    []
                ),

                "opportunities": analysis.get(
                    "opportunities",
                    []
                ),

                "short_term": analysis.get(
                    "short_term",
                    ""
                ),

                "medium_term": analysis.get(
                    "medium_term",
                    ""
                ),

                "long_term": analysis.get(
                    "long_term",
                    ""
                ),

                "price_target": analysis.get(
                    "price_target",
                    ""
                ),

                "important_news": analysis.get(
                    "important_news",
                    []
                )
            }
        }
    }

    return result