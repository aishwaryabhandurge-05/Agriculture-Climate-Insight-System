import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("agri_climate_data.csv")

st.title("🌾 Agriculture & Rainfall Q&A System")

state = st.text_input("Enter State (e.g., MAHARASHTRA)").upper()
year = st.number_input("Enter Year (e.g., 2013)", step=1)

if st.button("Get Insights"):
    state_df = df[(df['state'] == state) & (df['year'] == year)]

    if state_df.empty:
        st.error("❌ No data found for this state & year.")
    else:
        top_crops = (
            state_df.groupby('crop')['production']
            .sum()
            .sort_values(ascending=False)
            .head(3)
        )

        avg_rain = state_df['rainfall'].mean()

        st.subheader(f"Top Crops in {state} ({year})")
        st.write(top_crops)

        st.subheader("Average Rainfall")
        st.write(f"{avg_rain:.2f} mm")

        st.success("✅ Analysis Completed")
