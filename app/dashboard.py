import streamlit as st
import pandas as pd
import requests
import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.data_loader import (
    create_sample_payload,
    load_dataset,
    prepare_features
)

from app.model import (
    load_model,
    predict_single
)

from app.packet_monitor import simulate_packet_stream

# Page config
st.set_page_config(
    page_title="AI IDS Dashboard",
    layout="wide"
)

# Title
st.title("🛡️ AI-Powered Intrusion Detection Dashboard")
st.markdown(
    "Monitor network flow predictions and threat severity in real time."
)

# Layout
col1, col2 = st.columns([3, 1])

# Model status
with col2:
    st.subheader("Model Status")

    try:
        model = load_model()
        st.success("✅ Model Loaded")

    except Exception as exc:
        st.error(f"❌ Model Missing: {exc}")
        st.info(
            "Run:\n\n"
            "`python scripts/train_model.py --dataset data/sample_traffic.csv`"
        )

# Prediction section
with col1:
    st.subheader("Quick Prediction")

    payload = create_sample_payload()

    for key in payload:
        if isinstance(payload[key], (int, float)):
            payload[key] = st.number_input(
                key,
                value=float(payload[key])
            )
        else:
            payload[key] = st.text_input(
                key,
                value=str(payload[key])
            )

    if st.button("Predict Traffic"):
        try:
            result = predict_single(payload)

            st.success("Prediction Complete")
            st.json(result)

        except Exception as exc:
            st.error(f"Prediction Failed: {exc}")

# Dataset preview
st.divider()
st.subheader("Traffic Dataset Preview")

try:
    dataset = load_dataset("data/sample_traffic.csv")
    st.dataframe(dataset.head(10))

except Exception as exc:
    st.warning(f"Could not load dataset: {exc}")

# Simulated traffic stream
st.divider()
st.subheader("Live Packet Simulation")

if st.button("Start Packet Monitoring"):
    try:
        packets = simulate_packet_stream(
    "data/sample_traffic.csv"
)

        st.success("Monitoring Started")
        st.write(packets)

    except Exception as exc:
        st.error(f"Packet Monitor Error: {exc}")
