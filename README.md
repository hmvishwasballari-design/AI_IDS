# AI-Powered Intrusion Detection System

## Overview
A complete Python-based intrusion detection system powered by machine learning. The project detects malicious network traffic using models trained on network flow features, and exposes both a FastAPI inference service and a Streamlit dashboard for real-time monitoring.

## Features
- Detects DDoS, brute force, port scan, and benign traffic
- Real-time packet monitoring and threat detection
- Threat severity score for each prediction
- Streamlit dashboard for live visualization
- FastAPI inference endpoint for integration
- Training script that works with CICIDS dataset or sample traffic data

## Stack
- Python
- scikit-learn
- XGBoost
- FastAPI + Uvicorn
- Streamlit
- pyshark / scapy

## Getting Started
1. Create and activate a Python environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train the model using the sample data or CICIDS dataset:
   ```bash
   python scripts/train_model.py --dataset data/sample_traffic.csv
   ```
4. Start the API server:
   ```bash
   bash scripts/run_api.sh
   ```
5. Start the dashboard:
   ```bash
   bash scripts/run_dashboard.sh
   ```

## Dataset
The repository includes a small synthetic sample in `data/sample_traffic.csv` for testing.
For production, download the CICIDS dataset from the official source and pass the CSV path to the training script.

## API Endpoints
- `GET /health` - service health
- `POST /predict` - predict traffic label and severity
- `POST /batch_predict` - batch inference for multiple flows

## Notes
- Live packet capture requires `pyshark` and a working TShark installation.
- If you do not have root access or TShark, use the sample CSV and offline mode.
