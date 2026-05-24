import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Dynamic Food Waste Prediction System",
    layout="wide"
)

# Load data
df = pd.read_csv(
    "data/processed/output.csv"
)

st.title("🍽 Dynamic Food Waste Prediction System")

# KPI cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Meals Sold",
        int(df["Meals_Sold"].sum())
    )

with col2:
    st.metric(
        "Total Waste",
        round(df["Predicted_Waste"].sum(),2)
    )

with col3:
    st.metric(
        "Average Waste %",
        round(df["Waste_Percentage"].mean(),2)
    )


st.subheader("Restaurant Dataset")
st.dataframe(df.head())


# Meals trend
st.subheader("Meals Sold Trend")

fig1 = px.line(
    df,
    y="Meals_Sold"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)


# Waste chart
st.subheader("Predicted Waste")

fig2 = px.bar(
    df,
    y="Predicted_Waste"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# Inventory recommendations
st.subheader(
    "Inventory Recommendations"
)

st.dataframe(
    df[[
        "Rice_Recommendation",
        "Chicken_Recommendation",
        "Vegetables_Recommendation"
    ]]
)