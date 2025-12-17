# tools.py

def compare_sales(df, month1, month2):
    if month1 not in df["month"].values:
        return {"error": f"No data for month: {month1}"}

    if month2 not in df["month"].values:
        return {"error": f"No data for month: {month2}"}

    sales1 = df[df["month"] == month1]["sales"].iloc[0]
    sales2 = df[df["month"] == month2]["sales"].iloc[0]

    return {
        "month_1": month1,
        "sales_1": sales1,
        "month_2": month2,
        "sales_2": sales2,
        "difference": sales2 - sales1
    }


def get_monthly_trend(df, months):
    values = []

    for month in months:
        if month not in df["month"].values:
            return {"error": f"No data for month: {month}"}
        values.append(
            df[df["month"] == month]["sales"].iloc[0]
        )

    trend = "up" if values[-1] > values[0] else "down"

    return {
        "months": months,
        "values": values,
        "trend": trend
    }
