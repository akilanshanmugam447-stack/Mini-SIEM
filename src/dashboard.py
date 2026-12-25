
import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Mini SIEM",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Mini SIEM Dashboard")
st.write("Security Log Monitoring and Threat Detection")

conn = sqlite3.connect("database/siem.db")
df = pd.read_sql_query("SELECT * FROM alerts", conn)
conn.close()

if not df.empty:

    total_alerts = len(df)
    suspicious_ips = df["source_ip"].nunique()
    failed_attempts = int(df["failed_attempts"].sum())

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Alerts", total_alerts)
    col2.metric("Suspicious IPs", suspicious_ips)
    col3.metric("Failed Attempts", failed_attempts)

    st.subheader("🚨 Security Alerts")

    df["Severity"] = df["failed_attempts"].apply(
        lambda x: "HIGH" if x >= 4 else "MEDIUM"
    )

    st.dataframe(df, use_container_width=True)

    st.subheader("📊 Alerts by IP")
    st.bar_chart(df.groupby("source_ip")["failed_attempts"].sum())

    st.subheader("⚠️ Severity Summary")
    st.write(df["Severity"].value_counts())

else:
    st.info("No security alerts found.")

st.caption("Mini SIEM | Cybersecurity Project")
