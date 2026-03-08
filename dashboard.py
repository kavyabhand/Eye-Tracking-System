import streamlit as st
import pandas as pd
import time

st.title("Eye Tracking Quality Monitor")

log_file = "logs/quality_log.csv"

placeholder = st.empty()

while True:

    try:
        df = pd.read_csv(log_file, engine="python", on_bad_lines="skip")
        if df.empty:
            st.write("Waiting for data...")
            time.sleep(2)
            continue

        required_columns = ["precision", "noise", "data_loss", "quality"]
        if not set(required_columns).issubset(df.columns):
            st.error("Log file schema is invalid. Run the monitor to regenerate valid logs.")
            time.sleep(2)
            continue

        latest = df.iloc[-1]

        with placeholder.container():
            col1, col2, col3 = st.columns(3)
            col1.metric("Precision", round(latest["precision"], 2))
            col2.metric("Noise", round(latest["noise"], 2))
            col3.metric("Data Loss", round(latest["data_loss"], 2))

            st.write(f"### Quality: {latest['quality']}")
            st.write(f"**Recommendation:** {latest.get('recommendation', 'Tracking stable')}")

            chart_df = df[["precision", "noise", "data_loss"]].copy()
            st.line_chart(chart_df)

    except FileNotFoundError:
        st.write("Waiting for data...")
    except Exception as e:
        st.error(f"Unable to read log file: {e}")

    time.sleep(2)