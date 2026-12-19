
import streamlit as st
import pandas as pd
import os
import re
from collections import Counter

# Page configuration
st.set_page_config(
    page_title="FileWatch Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Dashboard title
st.title("🛡️ FileWatch Security Dashboard")
st.caption("File Integrity Monitoring — Security Overview")

LOG_FILE = "filewatch.log"

# Read log file
def load_logs():
    if not os.path.exists(LOG_FILE):
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            return file.readlines()
    except OSError as error:
        st.error(f"Unable to read log file: {error}")
        return []

logs = load_logs()

# Extract file change events
events = []

for line in logs:
    match = re.search(
        r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}).*?\b(ADDED|MODIFIED|DELETED)\b:?\s*(.*)",
        line
    )

    if match:
        events.append({
            "Timestamp": match.group(1),
            "Event": match.group(2),
            "File": match.group(3).strip()
        })

df = pd.DataFrame(
    events,
    columns=["Timestamp", "Event", "File"]
)

# Summary metrics
st.subheader("📊 Change Summary")

counts = Counter(df["Event"]) if not df.empty else Counter()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Changes", len(df))
col2.metric("Added", counts["ADDED"])
col3.metric("Modified", counts["MODIFIED"])
col4.metric("Deleted", counts["DELETED"])

st.divider()

# Change history
st.subheader("📋 Recent File Changes")

if not df.empty:
    st.dataframe(
        df.sort_values("Timestamp", ascending=False),
        width="stretch",
        hide_index=True
    )
else:
    st.info("No file change events found in filewatch.log.")

st.divider()

# Event chart
st.subheader("📈 File Change Overview")

if not df.empty:
    chart_data = (
        df.groupby("Event")
        .size()
        .reset_index(name="Count")
    )

    st.bar_chart(
        chart_data,
        x="Event",
        y="Count"
    )
else:
    st.info("The chart will appear after FileWatch records changes.")

# File change timeline
st.divider()
st.subheader("📅 File Change Timeline")

if not df.empty:
    timeline_df = df.copy()

    timeline_df["Timestamp"] = pd.to_datetime(
        timeline_df["Timestamp"],
        errors="coerce"
    )

    timeline_df = timeline_df.dropna(subset=["Timestamp"])

    daily_changes = (
        timeline_df
        .set_index("Timestamp")
        .resample("D")
        .size()
    )

    st.line_chart(daily_changes)
else:
    st.info("The timeline will appear after FileWatch records changes.")

# Refresh option
if st.button("🔄 Refresh Dashboard"):
    st.rerun()
