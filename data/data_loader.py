# data_loader.py

import pandas as pd


def load_sales_data(path=r"C:\Users\HP\Documents\Intern or Project\Project Mandiri\ai_sales_agent\data\Data\Sales_Data.xlsx"):
    df = pd.read_excel(path)

    df["month"] = df["month"].str.capitalize()

    return df
