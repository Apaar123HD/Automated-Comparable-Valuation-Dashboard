import pandas as pd
import streamlit as st
from main import Valuations
from main import fetch_data

st.title("Comparable Valuation Dashboard")
st.write("Analyze and compare valuation metrics of different stocks and export the data as a CSV file to implement into your models.")
tickers = st.text_input("Enter tickers (comma separated):").split(",")
time_period = st.selectbox("Select time period for data fetching:", ["1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "max"], index=3)
if st.button("Fetch and Analyze", use_container_width=True):
    tickers = [ticker.strip() for ticker in tickers]
    data_fetcher = fetch_data(tickers, time_period)
    data = data_fetcher.fetch_all_data()
    info = data_fetcher.fetch_info()
    
    valuations = Valuations(tickers, time_period)
    
    pe_ratios = valuations.PE_ratios()
    pb_ratios = valuations.PB_ratios()
    ev_ebitda_ratios = valuations.EV_EBITDA_ratios()
    ev_sales_ratios = valuations.EV_Sales_ratios()
    ROE_ratios = valuations.ROE_ratios()
    ROA_ratios = valuations.ROA_ratios()
    EBITDA_margins = valuations.EBITDA_margins()
    net_profit_margins = valuations.net_profit_margins()
    
    st.subheader("Valuation Metrics", divider="blue")
    
    valuation_df = pd.DataFrame({
        "P/E Ratios": pe_ratios,
        "P/B Ratios": pb_ratios,
        "EV/EBITDA Ratios": ev_ebitda_ratios,
        "EV/Sales Ratios": ev_sales_ratios,
        "ROE Ratios": ROE_ratios,
        "ROA Ratios": ROA_ratios,
        "EBITDA Margins": EBITDA_margins,
        "Net Profit Margins": net_profit_margins
    })
    
    st.dataframe(valuation_df, use_container_width=True)

    if st.download_button(
        label="Download data as CSV",
        data=valuation_df.to_csv().encode('utf-8'),
        file_name='valuation_metrics.csv',
        mime='text/csv',
        use_container_width=True
    ):
        st.success("File downloaded successfully!")

    