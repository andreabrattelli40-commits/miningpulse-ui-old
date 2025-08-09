import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(page_title="MiningPulse – Demo", layout="wide")
st.title("MiningPulse – Critical Threshold Demo")

CSV = "predictions_with_threshold.csv"
META = "sp_nft_001.json"

if not os.path.exists(CSV):
    st.error(f"Results CSV not found: {CSV}")
    st.stop()

df = pd.read_csv(CSV)

st.subheader("Predictions vs Critical Threshold")
cols = [c for c in ["value", "critical_threshold"] if c in df.columns]
if cols:
    st.line_chart(df[cols])
st.dataframe(df, use_container_width=True)

st.subheader("SP-NFT Metadata (demo)")
if os.path.exists(META):
    with open(META) as f:
        st.json(json.load(f))
else:
    st.info("Metadata file not found.")

st.caption("Tip: all 4 files must be in the repo root: app.py, requirements.txt, predictions_with_threshold.csv, sp_nft_001.json")
