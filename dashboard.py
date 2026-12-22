import streamlit as st
import pandas as pd
from database import initialize_database, get_events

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

# Load events from SQLite database
initialize_database()
events = get_events()

df = pd.DataFrame(
    events,
    columns=["Timestamp", "Event", "File"]
)

# Event type filter
st.subheader("🔎 Filter Events")

selected_event = st.selectbox(
    "Filter by event type",
    ["All", "ADDED", "MODIFIED", "DELETED"]
)

if selected_event != "All":
    df = df[df["Event"] == selected_event]

# Date filters
df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
df = df.dropna(subset=["Timestamp"])

date_col1, date_col2 = st.columns(2)

with date_col1:
    start_date = st.date_input("Start date", value=None)

with date_col2:
    end_date = st.date_input("End date", value=None)

if start_date and end_date and start_date > end_date:
    st.warning("Start date cannot be later than end date.")
    st.stop()

if start_date:
    df = df[df["Timestamp"].dt.date >= start_date]

if end_date:
    df = df[df["Timestamp"].dt.date <= end_date]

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
    st.info("No file change events found in the SQLite database.")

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
