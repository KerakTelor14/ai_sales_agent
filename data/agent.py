# agent.py

from tools import compare_sales, get_monthly_trend
from llm import explain_comparison, explain_trend


def detect_intent(text):
    text = text.lower()
    if "compare" in text:
        return "compare"
    if "trend" in text:
        return "trend"
    return "unknown"


def extract_months(text):
    months = []
    for m in ["january", "february", "march"]:
        if m in text.lower():
            months.append(m.capitalize())
    return months


def run_agent(user_input, df):
    intent = detect_intent(user_input)
    months = extract_months(user_input)

    if intent == "unknown":
        return "Sorry, I don't understand the request."

    if intent == "compare":
        if len(months) != 2:
            return "Please specify exactly two months."
        result = compare_sales(df, months[0], months[1])
        if "error" in result:
            return result["error"]
        return explain_comparison(result)

    if intent == "trend":
        if len(months) < 2:
            return "Please specify at least two months."
        result = get_monthly_trend(df, months)
        if "error" in result:
            return result["error"]
        return explain_trend(result)
