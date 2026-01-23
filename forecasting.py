#forecasting.py
import pandas as pd
from sklearn.linear_model import LinearRegression

def forecast_sales(df):
    df = df.copy()
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Month_Num"] = df["Order_Date"].dt.month

    monthly_sales = df.groupby("Month_Num")["Sales"].sum().reset_index()

    X = monthly_sales[["Month_Num"]]
    y = monthly_sales["Sales"]

    model = LinearRegression()
    model.fit(X, y)

    future_months = pd.DataFrame({"Month_Num": [6, 7, 8]})
    predictions = model.predict(future_months)

    forecast_df = pd.DataFrame({
        "Month": ["June", "July", "August"],
        "Predicted Sales (₹)": predictions.astype(int)
    })

    return forecast_df
