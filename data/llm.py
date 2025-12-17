# llm.py

def explain_comparison(result: dict) -> str:
    diff = result["difference"]

    if diff > 0:
        direction = "increased"
    elif diff < 0:
        direction = "decreased"
    else:
        direction = "stayed the same"

    return (
        f"Sales in {result['month_2']} {direction} compared to "
        f"{result['month_1']} by {abs(diff)} units."
    )


def explain_trend(result: dict) -> str:
    trend = result["trend"]
    months = ", ".join(result["months"])

    return f"The sales trend from {months} is {trend}."
