
import streamlit as st
import time
import pandas as pd
sales_data = {
    "Q1 2024": 1.2,
    "Q2 2024": 1.5,
    "Q3 2024": 1.3,
    "Q4 2024": 1.6,}

st.title("Business Performance Dashboard")
st.write("This dashboard is to analyse the company recent business performance.")
st.header("Quarter Revenue Overview")
col1,col2,col3 = st.columns(3)
with col1:
  st.header("Quarter 1 revenue")
  st.write("Q1: $1.4 million")
with col2:
  st.header("Quarter 2 revenue")
  st.write("Q2: $1.5 million")
with col3:
  st.header("Quarter 3 revenue")
  st.write("Q3: $1.3 million")
  
tab1, tab2, tab3 = st.tabs(["Sales Data","Customer Insight","Market Trend"])
with tab1:
  st.write("Sales Data")
  for quarter, rev in sales_data.items():
      st.write(f"{quarter}: {rev}")
  df = pd.DataFrame(
        {"Revenue (in M$)": list(sales_data.values())},
        index=list(sales_data.keys()))
  st.bar_chart(df, height=200)
with tab2:
    st.write("Customer Insights")
    customer_feedback = ["Great service!","Very satisfied with the product quality.","Quick delivery and excellent support."]
    for feedback in customer_feedback:
        st.write(f"- {feedback}")
with tab3:
    st.write("Market Trends")
    market_trends = {"Eco-friendly products": "Increasing demand","Online shopping": "Continued growth","Subscription services": "Rising popularity"}
    for trend, status in market_trends.items():
        st.write(f"{trend}: {status}")
with st.expander("More Information"):
    st.write("Data was collected through surveys, customer feedback forms, ""and official sales reports.")
placeholder = st.empty()
for i in range(6):
    placeholder.write(f"Loading data... {i * 20}% complete")
    time.sleep(1)
placeholder.write("Data loading complete. Displaying business insights.")
business_insights = ["Revenue increased by 15% in Q1 2024.","Customer satisfaction improved by 10%.","Market trends show a growing demand for eco-friendly products."]
for insight in business_insights:
    placeholder.write(insight)
    time.sleep(2)

st.subheader("Interactive Revenue Checker")
quarters = list(sales_data.keys())
selected_quarter = st.selectbox("Select a quarter:", quarters)

st.write(f"Revenue for {selected_quarter}: ${sales_data[selected_quarter]}M")

growth = st.slider("Adjust growth percentage:", 0, 50, 10)
base_revenue = sales_data[selected_quarter]
adjusted_revenue = base_revenue * (1 + growth / 100)

st.write(f"Adjusted Revenue for {selected_quarter}: ${adjusted_revenue:.2f}M")
if st.button("Show Motivation"):
    st.success("Keep pushing for growth! 🚀")


  

    
             
                                                       
    
                                                       
                                                       
  
