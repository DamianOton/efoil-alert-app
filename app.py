import streamlit as st
import json
from datetime import datetime

# === Load the JSON data ===
try:
    with open("ideal_days.json", "r") as f:
        ideal_days = json.load(f)
except FileNotFoundError:
    st.error("❌ 'ideal_days.json' file not found.")
    st.stop()

# === UI Title ===
st.title("🏄 eFoil Calendar – Whitstable")
st.markdown("Shows upcoming days with ideal eFoil conditions.")

# === Display Calendar Info ===
if ideal_days:
    for day in ideal_days:
        date_obj = datetime.strptime(day["date"], "%Y-%m-%d")
        formatted_date = date_obj.strftime("%A %d %B %Y")
        st.markdown(f"### 📅 {formatted_date}")
        st.write(day["reason"])
        st.divider()
else:
    st.info("No ideal days found yet.")
