import streamlit as st
import pandas as pd
import time

st.title("Eye Tracking Quality Monitor")

log_file = "logs/quality_log.csv"

placeholder = st.empty()

while True:

    try:
        df = pd.read_csv(log_file)
        latest = df.iloc[-1]

        with placeholder.container():

            st.metric("Precision", round(latest["precision"],2))
            st.metric("Noise", round(latest["noise"],2))
            st.metric("Data Loss", round(latest["data_loss"],2))

            st.write("### Quality Status:", latest["quality"])

            st.line_chart(df[["precision","noise","data_loss"]])

    except:
        st.write("Waiting for data...")

    time.sleep(2)