import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_sales(df):
    if df.empty:
        return [], 0

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])

    df["month"] = df["order_date"].dt.to_period("M")
    monthly = df.groupby("month")["total_amount"].sum().reset_index()

    if len(monthly) < 2:
        return monthly["total_amount"].tolist(), 0

    monthly["index"] = range(len(monthly))

    X = monthly[["index"]]
    y = monthly["total_amount"]

    model = LinearRegression()
    model.fit(X, y)

    next_index = np.array([[len(monthly)]])
    prediction = model.predict(next_index)[0]

    sales_list = monthly["total_amount"].tolist()
    sales_list.append(round(float(prediction), 2))

    return sales_list, round(float(prediction), 2)