from dotenv import load_dotenv
import requests
import os

from fundamentals import get_fundamentals
from financials import get_financials
from technicals import get_technicals
from ai_engine import analyze_stock
from score_engine import total_score
from analysis_formatter import build_frontend_result

load_dotenv()

FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")


# ==========================================
# HÄMTA AKTIEKURS
# ==========================================

def get_stock_price(symbol):

    url = (
        f"https://finnhub.io/api/v1/quote"
        f"?symbol={symbol}"
        f"&token={FINNHUB_API_KEY}"
    )

    data = requests.get(url).json()

    if "c" not in data:
        return None

    return data


# ==========================================
# HÄMTA NYHETER
# ==========================================

def get_news(symbol):

    url = (
        f"https://finnhub.io/api/v1/company-news"
        f"?symbol={symbol}"
        f"&from=2026-07-20"
        f"&to=2026-08-04"
        f"&token={FINNHUB_API_KEY}"
    )

    data = requests.get(url).json()

    if not data:
        return "Inga nyheter."

    text = ""

    for article in data[:5]:
        text += f"- {article['headline']}\n"

    return text


# ==========================================
# HUVUDANALYS
# ==========================================

def analyze_symbol(symbol):

    symbol = symbol.upper().strip()

    print(f"\n📊 Startar analys av {symbol}")

    # ======================================
    # 1. KURS
    # ======================================

    print("1")

    kurs = get_stock_price(symbol)

    if not kurs:
        return {
            "success": False,
            "error": "Kunde inte hitta aktien."
        }

    print("2")

    # ======================================
    # 2. FUNDAMENTAL DATA
    # ======================================

    fundamental = get_fundamentals(symbol)

    print("3")

    # ======================================
    # 3. FINANSIELL DATA
    # ======================================

    financials = get_financials(symbol)

    print("4")

    # ======================================
    # 4. TEKNISK DATA
    # ======================================

    technicals = get_technicals(symbol)

    print("5")

    # ======================================
    # 5. NYHETER
    # ======================================

    nyheter = get_news(symbol)

    print("6")

    # ======================================
    # SKAPA INFORMATION TILL AI
    # ======================================

    info = f"""
Aktie: {symbol}

================================
PRISDATA
================================

Nuvarande pris: {kurs.get('c')} USD
Dagens högsta: {kurs.get('h')} USD
Dagens lägsta: {kurs.get('l')} USD
Öppning: {kurs.get('o')} USD
Föregående stängning: {kurs.get('pc')} USD

================================
FUNDAMENTAL DATA
================================

Bolag: {fundamental.get('company')}
Sektor: {fundamental.get('sector')}
Bransch: {fundamental.get('industry')}

Börsvärde: {fundamental.get('market_cap')}
P/E: {fundamental.get('pe')}
Forward P/E: {fundamental.get('forward_pe')}
EPS: {fundamental.get('eps')}
Beta: {fundamental.get('beta')}
Utdelning: {fundamental.get('dividend_yield')}
Anställda: {fundamental.get('employees')}

52v högsta: {fundamental.get('fifty_two_week_high')}
52v lägsta: {fundamental.get('fifty_two_week_low')}

Analytikernas riktkurs:
{fundamental.get('target_mean_price')}

Analytikernas rekommendation:
{fundamental.get('recommendation')}

================================
FINANSIELL DATA
================================

Omsättning: {financials.get('revenue')}
Bruttovinst: {financials.get('gross_profit')}
EBITDA: {financials.get('ebitda')}
Nettovinst: {financials.get('net_income')}
Fritt kassaflöde: {financials.get('free_cash_flow')}
Operativt kassaflöde: {financials.get('operating_cash_flow')}
Kassa: {financials.get('total_cash')}
Skulder: {financials.get('total_debt')}
Skuld/Eget kapital: {financials.get('debt_to_equity')}
Current Ratio: {financials.get('current_ratio')}
Quick Ratio: {financials.get('quick_ratio')}
Vinstmarginal: {financials.get('profit_margin')}
Bruttomarginal: {financials.get('gross_margin')}
Operativ marginal: {financials.get('operating_margin')}
ROE: {financials.get('return_on_equity')}
ROA: {financials.get('return_on_assets')}
Omsättningstillväxt: {financials.get('revenue_growth')}
Vinsttillväxt: {financials.get('earnings_growth')}
PEG-tal: {financials.get('peg_ratio')}
Price/Book: {financials.get('price_to_book')}
Enterprise Value: {financials.get('enterprise_value')}
EV/EBITDA: {financials.get('enterprise_to_ebitda')}

================================
TEKNISK DATA
================================

Nuvarande kurs: {technicals.get('current_price')}
SMA20: {technicals.get('sma20')}
SMA50: {technicals.get('sma50')}
SMA200: {technicals.get('sma200')}
RSI: {technicals.get('rsi')}
MACD: {technicals.get('macd')}
MACD Signal: {technicals.get('macd_signal')}
52v högsta: {technicals.get('52_week_high')}
52v lägsta: {technicals.get('52_week_low')}

================================
NYHETER
================================

{nyheter}
"""

    print("\n🤖 Börspuls AI\n")

    # ======================================
    # AI ANALYS
    # ======================================

    analysis = analyze_stock(info)

    print("\nDEBUG 1 - ANALYSIS RETURNERAD")
    print(repr(analysis))

    print("DEBUG 2 - TYPE")
    print(type(analysis))

    if not isinstance(analysis, dict):

        return {
            "success": False,
            "error": "AI returnerade inte ett dictionary-objekt."
        }

    if not analysis.get("success"):

        return {
            "success": False,
            "error": analysis.get(
                "error",
                "AI-analysen misslyckades."
            )
        }

    # ======================================
    # BÖRSPULS SCORE
    # ======================================

    news_score = analysis.get("news_score", 50)

    scores = total_score(
        financials,
        technicals,
        news_score
    )

    # Viktigt:
    # Vår score_engine bestämmer slutresultatet.
    # GPT:s egna score skrivs över.

    analysis["fundamental_score"] = scores["financial"]
    analysis["technical_score"] = scores["technical"]
    analysis["news_score"] = scores["news"]
    analysis["score"] = scores["total"]

    # ======================================
    # SKAPA FRONTEND RESULTAT
    # ======================================

    frontend_result = build_frontend_result(
        symbol,
        fundamental,
        financials,
        technicals,
        analysis,
        scores
    )

    return frontend_result


# ==========================================
# TERMINAL-LÄGE
# ==========================================

if __name__ == "__main__":

    while True:

        fråga = input(
            "\n📈 Vilken aktie vill du analysera? "
            "(exit för att avsluta): "
        )

        if fråga.lower() == "exit":
            break

        result = analyze_symbol(fråga)

        if not result.get("success"):

            print("\n❌ FEL:")
            print(result.get("error", "Okänt fel."))
            continue

        # ==================================
        # SCORE
        # ==================================

        scores = result.get("advanced", {}).get("scores", {})

        print("\n")
        print("======================================")
        print("📊 BÖRSPULS SCORE")
        print("======================================")

        print(
            f"💰 Fundamental: "
            f"{scores.get('fundamental', 0)}/100"
        )

        print(
            f"📈 Teknisk:     "
            f"{scores.get('technical', 0)}/100"
        )

        print(
            f"📰 Nyheter:     "
            f"{scores.get('news', 0)}/100"
        )

        print("--------------------------------------")

        print(
            f"⭐ TOTAL SCORE:  "
            f"{result.get('score', 0)}/100"
        )

        print("======================================")

        # ==================================
        # REKOMMENDATION
        # ==================================

        print("\n")
        print("======================================")
        print("🤖 BÖRSPULS AI-ANALYS")
        print("======================================")

        print(
            f"\nRekommendation: "
            f"{result.get('recommendation', 'BEHÅLL')}"
        )

        print(
            f"Risk: "
            f"{result.get('risk', 'MEDEL')}"
        )

        simple = result.get("simple", {})

        conclusion = simple.get("conclusion", {})

        print(
            f"\nSammanfattning:\n"
            f"{simple.get('company_health', {}).get('explanation', '')}"
        )

        print(
            f"\nVarför:\n"
            f"{conclusion.get('explanation', '')}"
        )

        # ==================================
        # STYRKOR
        # ==================================

        ai = result.get("advanced", {}).get("ai", {})

        print("\n======================================")
        print("💪 STYRKOR")
        print("======================================")

        for item in ai.get("strengths", []):
            print(f"• {item}")

        # ==================================
        # SVAGHETER
        # ==================================

        print("\n======================================")
        print("⚠️ SVAGHETER")
        print("======================================")

        for item in ai.get("weaknesses", []):
            print(f"• {item}")

        # ==================================
        # RISKER
        # ==================================

        print("\n======================================")
        print("🚨 RISKER")
        print("======================================")

        for item in ai.get("risks", []):
            print(f"• {item}")

        # ==================================
        # MÖJLIGHETER
        # ======================================

        print("\n======================================")
        print("🚀 MÖJLIGHETER")
        print("======================================")

        for item in ai.get("opportunities", []):
            print(f"• {item}")

        # ==================================
        # PROGNOS
        # ==================================

        print("\n======================================")
        print("📅 PROGNOS")
        print("======================================")

        print(
            f"\nKort sikt:\n"
            f"{ai.get('short_term', '')}"
        )

        print(
            f"\nMedellång sikt:\n"
            f"{ai.get('medium_term', '')}"
        )

        print(
            f"\nLång sikt:\n"
            f"{ai.get('long_term', '')}"
        )

        # ==================================
        # VIKTIGASTE NYHETER
        # ==================================

        print("\n======================================")
        print("📰 VIKTIGASTE NYHETER")
        print("======================================")

        for news in ai.get("important_news", []):

            if isinstance(news, dict):

                title = (
                    news.get("title")
                    or news.get("headline")
                    or "Okänd nyhet"
                )

                reason = (
                    news.get("reason")
                    or news.get("why")
                    or ""
                )

                print(f"\n• {title}")

                if reason:
                    print(f"  Varför: {reason}")

            elif isinstance(news, str):

                print(f"\n• {news}")

        print("\n======================================")
        print("📈 Analysen klar")
        print("======================================")