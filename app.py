import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Personal Fitness Tracker",
    page_icon="💪",
    layout="wide"
)

DATA_FILE = "exam1.csv"
REQUIRED_COLUMNS = ["Date", "Activity Type", "Duration", "Calories Burned"]

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE, parse_dates=["Date"], skipinitialspace=True)
    for col in REQUIRED_COLUMNS:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
    df["Duration"] = pd.to_numeric(df["Duration"], errors="coerce")
    df["Calories Burned"] = pd.to_numeric(df["Calories Burned"], errors="coerce")
    df = df.dropna(subset=REQUIRED_COLUMNS)
    df["Calories per Minute"] = np.where(
        df["Duration"] > 0,
        df["Calories Burned"] / df["Duration"],
        0
    )
    return df

st.title("💪 Personal Fitness Tracker Dashboard")
st.caption("Track activities, monitor calories, and understand your fitness progress.")

try:
    data = load_data()
except Exception as e:
    st.error(f"Could not load {DATA_FILE}: {e}")
    st.info("Make sure exam1.csv is in the same GitHub repository folder as app.py.")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")
activity_options = sorted(data["Activity Type"].dropna().unique().tolist())
selected_activities = st.sidebar.multiselect(
    "Select activity type",
    activity_options,
    default=activity_options
)

min_date = data["Date"].min().date()
max_date = data["Date"].max().date()
date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered = data[data["Activity Type"].isin(selected_activities)].copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        filtered["Date"].dt.date.between(start_date, end_date)
    ]

if filtered.empty:
    st.warning("No activities match the selected filters. Change the filters to see your data.")
    st.stop()

# KPI cards
total_activities = len(filtered)
total_calories = filtered["Calories Burned"].sum()
total_duration = filtered["Duration"].sum()
average_calories = filtered["Calories Burned"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Activities", f"{total_activities:,}")
c2.metric("Calories Burned", f"{total_calories:,.0f} kcal")
c3.metric("Total Duration", f"{total_duration:,.0f} min")
c4.metric("Avg. Calories / Activity", f"{average_calories:,.1f} kcal")

st.divider()

# Charts row 1
left, right = st.columns(2)
with left:
    st.subheader("⏱️ Time Spent on Activities")
    duration_by_activity = (
        filtered.groupby("Activity Type", as_index=False)["Duration"].sum()
    )
    fig_bar = px.bar(
        duration_by_activity,
        x="Activity Type",
        y="Duration",
        color="Activity Type",
        text_auto=".0f",
        labels={"Duration": "Total Duration (minutes)"},
        template="plotly_white"
    )
    fig_bar.update_layout(showlegend=False)
    st.plotly_chart(fig_bar, use_container_width=True)

with right:
    st.subheader("🔥 Calories Burned Over Time")
    daily = (
        filtered.groupby("Date", as_index=False)["Calories Burned"].sum()
        .sort_values("Date")
    )
    fig_line = px.line(
        daily,
        x="Date",
        y="Calories Burned",
        markers=True,
        labels={"Calories Burned": "Calories (kcal)"},
        template="plotly_white"
    )
    st.plotly_chart(fig_line, use_container_width=True)

# Charts row 2
left, right = st.columns(2)
with left:
    st.subheader("📊 Activity Distribution")
    counts = filtered["Activity Type"].value_counts().rename_axis("Activity Type").reset_index(name="Count")
    fig_pie = px.pie(
        counts,
        names="Activity Type",
        values="Count",
        hole=0.38,
        template="plotly_white"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with right:
    st.subheader("🔗 Fitness Data Correlation")
    corr_cols = ["Duration", "Calories Burned", "Calories per Minute"]
    corr = filtered[corr_cols].corr()
    fig_heat = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        aspect="auto"
    )
    st.plotly_chart(fig_heat, use_container_width=True)

st.divider()
st.subheader("📋 Fitness Activity Records")
st.dataframe(
    filtered.sort_values("Date", ascending=False),
    use_container_width=True,
    hide_index=True
)

csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download filtered fitness data",
    data=csv_bytes,
    file_name="fitness_activity_report.csv",
    mime="text/csv"
)

# Add activity to a downloadable session dataset
with st.expander("➕ Add a new activity"):
    with st.form("add_activity_form"):
        new_date = st.date_input("Activity date", value=pd.Timestamp.today().date())
        new_activity = st.selectbox(
            "Activity type",
            ["Running", "Yoga", "Cycling", "Walking", "Other"]
        )
        if new_activity == "Other":
            new_activity = st.text_input("Enter activity name")
        new_duration = st.number_input("Duration (minutes)", min_value=1.0, step=1.0)
        new_calories = st.number_input("Calories burned (kcal)", min_value=1.0, step=1.0)
        submitted = st.form_submit_button("Add activity")
        if submitted:
            if not str(new_activity).strip():
                st.error("Please enter an activity name.")
            else:
                new_row = pd.DataFrame([{
                    "Date": pd.to_datetime(new_date),
                    "Activity Type": str(new_activity).strip(),
                    "Duration": float(new_duration),
                    "Calories Burned": float(new_calories),
                    "Calories per Minute": float(new_calories) / float(new_duration)
                }])
                updated = pd.concat([data, new_row], ignore_index=True)
                st.success("Activity added for this session. Download the updated data below.")
                st.dataframe(updated.tail(5), use_container_width=True, hide_index=True)
                st.download_button(
                    "⬇️ Download updated fitness data",
                    data=updated.to_csv(index=False).encode("utf-8"),
                    file_name="updated_fitness_data.csv",
                    mime="text/csv",
                    key="download_updated"
                )

st.caption("Personal Fitness Tracker | Built with Python, Pandas, NumPy and Streamlit")
