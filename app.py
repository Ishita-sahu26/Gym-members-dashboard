import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image

# Page setting
st.set_page_config(page_title="Gym Members Exercise Dashboard", layout="wide")

# ---- LOAD DATA ----
@st.cache_data
def load_data():
    df = pd.read_csv("gym_members_exercise_tracking.csv")
    return df

df = load_data()

# ---- SIDEBAR ----
st.sidebar.header("Filter Data")
workout_type = st.sidebar.multiselect(
    "Workout Type:",
    options=df["Workout_Type"].unique(),
    default=df["Workout_Type"].unique()
)

gender = st.sidebar.multiselect(
    "Gender:",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

experience = st.sidebar.multiselect(
    "Experience Level:",
    options=df["Experience_Level"].unique(),
    default=df["Experience_Level"].unique()
)

# Filter data
filtered_df = df.query("Workout_Type == @workout_type & Gender == @gender & Experience_Level == @experience")

# ---- MAIN DASHBOARD ----
st.title("🏋️‍♀️ Gym Members Exercise Tracking Dashboard")
st.markdown("Explore trends in workout performance, calories burned, and member characteristics.")

# ---- TOP KPIs ----
avg_calories = round(filtered_df["Calories_Burned"].mean(), 1)
avg_bpm = round(filtered_df["Avg_BPM"].mean(), 1)
avg_bmi = round(filtered_df["BMI"].mean(), 2)
avg_fat = round(filtered_df["Fat_Percentage"].mean(), 1)

col1, col2, col3, col4 = st.columns(4)
col1.metric("🔥 Avg Calories Burned", f"{avg_calories}")
col2.metric("❤️ Avg Heart Rate (BPM)", f"{avg_bpm}")
col3.metric("⚖️ Avg BMI", f"{avg_bmi}")
col4.metric("💪 Avg Body Fat %", f"{avg_fat}")

st.markdown("---")

# ---- VISUAL INSIGHTS ----
tab1, tab2, tab3 = st.tabs(["📊 Overview", "🧍 Demographics", "📈 Workout Insights"])

with tab1:
    st.subheader("Calories Burned by Workout Type")
    fig1 = px.box(filtered_df, x="Workout_Type", y="Calories_Burned", color="Workout_Type", title="Calories Distribution by Workout Type")
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("BMI vs Calories Burned")
    fig2 = px.scatter(filtered_df, x="BMI", y="Calories_Burned", color="Workout_Type", size="Session_Duration (hours)",
                      hover_data=["Age", "Gender"], title="BMI vs Calories Burned Scatter Plot")
    st.plotly_chart(fig2, use_container_width=True)

with tab2:
    st.subheader("Age Distribution by Gender")
    fig3 = px.histogram(filtered_df, x="Age", color="Gender", barmode="overlay", nbins=20,
                        title="Age Distribution by Gender")
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Workout Frequency by Experience Level")
    fig4 = px.bar(filtered_df, x="Experience_Level", y="Workout_Frequency (days/week)", color="Gender",
                  barmode="group", title="Workout Frequency vs Experience Level")
    st.plotly_chart(fig4, use_container_width=True)

with tab3:
    st.subheader("Average Heart Rate vs Workout Duration")
    fig5 = px.scatter(filtered_df, x="Session_Duration (hours)", y="Avg_BPM", color="Workout_Type",
                      size="Calories_Burned", hover_data=["Age", "Gender"], title="Duration vs Avg BPM")
    st.plotly_chart(fig5, use_container_width=True)

    st.subheader("Water Intake vs Fat Percentage")
    fig6 = px.scatter(filtered_df, x="Water_Intake (liters)", y="Fat_Percentage", color="Workout_Type",
                      symbol="Gender", trendline="ols", title="Hydration vs Body Fat Analysis")
    st.plotly_chart(fig6, use_container_width=True)

# ---- RAW DATA ----
st.markdown("---")
with st.expander("📋 View Raw Dataset"):
    st.dataframe(filtered_df)

# ---- FOOTER ----
st.markdown("""
---
👟 **Gym Analytics Dashboard**  
Built with ❤️ using [Streamlit](https://streamlit.io)
""")
