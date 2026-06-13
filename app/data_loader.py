import pandas as pd

NUMERIC_FEATURES = [
    "duration",
    "total_fwd_pkts",
    "total_bwd_pkts",
    "fwd_pkt_len_mean",
    "bwd_pkt_len_mean",
    "flow_bytes_s",
    "mean_flow_pkt_len",
]

CATEGORICAL_FEATURES = ["protocol"]
TARGET_COLUMN = "label"

LABEL_MAPPING = {
    "Benign": 0,
    "DDoS": 1,
    "Brute Force": 2,
    "Port Scan": 3,
}

REVERSE_LABEL_MAPPING = {v: k for k, v in LABEL_MAPPING.items()}


def load_dataset(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = NUMERIC_FEATURES + CATEGORICAL_FEATURES + [TARGET_COLUMN]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Dataset missing required columns: {missing}")
    return df


def prepare_features(df: pd.DataFrame):
    X = df[NUMERIC_FEATURES].copy()
    if "protocol" in df.columns:
        X = pd.concat([X, pd.get_dummies(df["protocol"].fillna("UNKNOWN"), prefix="protocol")], axis=1)
    return X


def prepare_target(df: pd.DataFrame):
    return df[TARGET_COLUMN].map(LABEL_MAPPING).astype(int)


def create_sample_payload():
    return {
        "duration": 12.0,
        "total_fwd_pkts": 20,
        "total_bwd_pkts": 0,
        "fwd_pkt_len_mean": 600,
        "bwd_pkt_len_mean": 0,
        "flow_bytes_s": 12000,
        "mean_flow_pkt_len": 600,
        "protocol": "TCP",
    }
