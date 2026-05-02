import pandas as pd
import streamlit as st
from .compare import compare

st.set_page_config(page_title="Attribution comparison", layout="wide")
st.title("Multi-touch attribution: model comparison")

uploaded = st.file_uploader("Upload touchpoints CSV", type=["csv"])
if uploaded is None:
    st.info("Defaulting to bundled synthetic dataset (data/touchpoints.csv).")
    df = pd.read_csv("data/touchpoints.csv")
else:
    df = pd.read_csv(uploaded)

result = compare(df)
st.subheader("Credit per channel, by model")
st.dataframe(result.round(2))
st.bar_chart(result)
st.caption(
    "First-touch and last-touch are extremes; Markov captures the contribution of "
    "channels that don't close deals but enable other channels to."
)
