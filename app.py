from flask import Flask, render_template
from data_loader import load_all_data
import pandas as pd
import json

app = Flask(__name__)

@app.route("/")
def dashboard():

    df = load_all_data()

    if df.empty:
        return "No Data Loaded"

    # Convert Date
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Convert Total Amount
    df["total_amount"] = pd.to_numeric(df["total_amount"], errors="coerce")

    # Drop invalid rows
    df = df.dropna(subset=["date", "total_amount"])

    # Create Month column
    df["month"] = df["date"].dt.to_period("M").astype(str)

    # Group monthly sales
    monthly_sales = df.groupby("month")["total_amount"].sum().reset_index()

    total_sales = df["total_amount"].sum()
    total_orders = len(df)

    return render_template(
        "dashboard.html",
        total_sales=round(total_sales, 2),
        total_orders=total_orders,
        monthly_sales=monthly_sales.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)