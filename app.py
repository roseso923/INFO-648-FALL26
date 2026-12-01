import streamlit as st
import pandas as pd

st.title("Churn baby Churn")
df=pd.read_csv("Telco_customer_churn.csv")

#add in a filter
contract = st.selectbox("Contract",df["Contract"].unique())

filtered = df[df["Contract"] == contract]

#write some metrics
st.write("Customers:", len(filtered))
st.write("Churn rate:", round(filtered["Churn Value"].mean(), 3))
st.write("I like Penguins")


st.dataframe(filtered)
#Lets add a barchart
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()
st.bar_chart(churn_by_internet)

#Lets add linecahrt
churn_by_tenure = filtered.groupby("Tenure Months")["Churn Value"].mean()
st.line_chart(churn_by_tenure)

