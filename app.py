import streamlit as st
import pandas as pd
import plotly.express as px

from database import create_database, fetch_data
from forecasting import forecast_sales

st.set_page_config(
    page_title="Sales BI Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    h1, h2 {
        color: #1f2937;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("# 📊 Sales Analytics & Business Intelligence Dashboard")
st.markdown("### Data-driven insights for smarter business decisions")
st.markdown("---")

create_database()
df = fetch_data()

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

st.sidebar.header("🔎 Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(region_filter)) &
    (df["Category"].isin(category_filter))
]

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_order_value = filtered_df["Sales"].mean()

c1, c2, c3 = st.columns(3)
c1.metric("💰 Total Sales", f"₹ {total_sales:,.0f}")
c2.metric("📈 Total Profit", f"₹ {total_profit:,.0f}")
c3.metric("🧾 Avg Order Value", f"₹ {avg_order_value:,.0f}")

st.markdown("---")

sales_region = filtered_df.groupby("Region")["Sales"].sum().reset_index()
fig_region = px.bar(sales_region, x="Region", y="Sales", title="Sales by Region", text_auto=True)

profit_category = filtered_df.groupby("Category")["Profit"].sum().reset_index()
fig_category = px.pie(profit_category, names="Category", values="Profit", title="Profit Distribution by Category")

col1, col2 = st.columns(2)
col1.plotly_chart(fig_region, use_container_width=True)
col2.plotly_chart(fig_category, use_container_width=True)

monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reset_index()
fig_trend = px.line(monthly_sales, x="Month", y="Sales", markers=True, title="Monthly Sales Trend")
st.plotly_chart(fig_trend, use_container_width=True)

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
    .head(5)
)

fig_products = px.bar(top_products, x="Product", y="Sales", title="Top 5 Products by Sales", text_auto=True)
st.plotly_chart(fig_products, use_container_width=True)

st.markdown("## 🔮 Sales Forecasting (Machine Learning)")
forecast_df = forecast_sales(filtered_df)
st.dataframe(forecast_df, use_container_width=True)

st.markdown("## 📋 Sales Data")
st.dataframe(filtered_df, use_container_width=True)
