"""A tiny Streamlit app to confirm you can run and preview web apps.

Run it from the terminal:  streamlit run setup-check/app.py
Codespaces opens the app in a new browser tab (port 8501).
"""
import numpy as np
import pandas as pd
import streamlit as st

st.title("Catamount Cubs Code: setup check")
st.write("If you can see this page, you're ready to build and share web apps on event day.")

# Made-up example data, just for testing the chart
days = st.slider("Days to show", min_value=7, max_value=60, value=30)
rng = np.random.default_rng(seed=11)
data = pd.DataFrame(
    {"Example value": rng.normal(loc=50, scale=8, size=days).cumsum() / np.arange(1, days + 1)},
    index=pd.RangeIndex(1, days + 1, name="Day"),
)
st.line_chart(data)

name = st.text_input("Your first name")
if name:
    st.success(f"Nice work, {name}! Your codespace can run Streamlit apps. See you on December 11.")
