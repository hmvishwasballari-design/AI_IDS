import joblib
import pandas as pd
from pathlib import Path

from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

from app.data_loader import (
    load_dataset,
    prepare_features,
    prepare_target,
    REVERSE_LABEL_MAPPING
)

# Model directory
MODEL_DIR = Path(__file__).resolve().parent.parent / "model"
MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "ids_model.joblib"


def train_model(dataset_path: str, test_size: float = 0.2, random_state: int = 42):
    df = load_dataset(dataset_path)

    X = prepare_features(df)
    y = prepare_target(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state
    )

    model = XGBClassifier(
        objective="multi:softprob",
        eval_metric="mlogloss",
        n_estimators=80,
        max_depth=5,
        learning_rate=0.1,
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    accuracy = accuracy_score(y_test, preds)

    labels_present = sorted(set(y_test) | set(preds))

    report = classification_report(
        y_test,
        preds,
        labels=labels_present,
        target_names=[
            REVERSE_LABEL_MAPPING[i]
            for i in labels_present
        ]
    )

    joblib.dump(model, MODEL_PATH)

    print(f"Model saved to {MODEL_PATH}")
    print(f"Accuracy: {accuracy:.4f}")
    print(report)

    return model


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Run training first."
        )

    return joblib.load(MODEL_PATH)


def prepare_input(features: dict):
    df = pd.DataFrame([features])

    # One-hot encode protocol
    protocol = str(df["protocol"].iloc[0]).upper()

    df["protocol_TCP"] = 1 if protocol == "TCP" else 0
    df["protocol_UDP"] = 1 if protocol == "UDP" else 0

    # Remove original protocol column
    df.drop(columns=["protocol"], inplace=True)

    # Match training feature order
    expected_columns = [
        "duration",
        "total_fwd_pkts",
        "total_bwd_pkts",
        "fwd_pkt_len_mean",
        "bwd_pkt_len_mean",
        "flow_bytes_s",
        "mean_flow_pkt_len",
        "protocol_TCP",
        "protocol_UDP"
    ]

    for col in expected_columns:
        if col not in df.columns:
            df[col] = 0

    df = df[expected_columns]

    return df

    protocol_mapping = {
        "TCP": 0,
        "UDP": 1,
        "ICMP": 2
    }

    if "protocol" in features:
        features["protocol"] = protocol_mapping.get(
            str(features["protocol"]).upper(),
            0
        )

    return pd.DataFrame([features])


def predict_single(features: dict):
    model = load_model()

    feature_df = prepare_input(features)

    prediction = model.predict(feature_df)[0]
    probabilities = model.predict_proba(feature_df)[0]

    return {
        "prediction": int(prediction),
        "confidence": float(max(probabilities))
    }
