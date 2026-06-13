import argparse
from pathlib import Path
from app.model import train_model


def main():
    parser = argparse.ArgumentParser(description="Train the AI IDS model")
    parser.add_argument("--dataset", type=str, default="data/sample_traffic.csv", help="Path to a CSV dataset")
    parser.add_argument("--test-size", type=float, default=0.2, help="Test split size")
    args = parser.parse_args()

    dataset_path = Path(args.dataset)
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found at {dataset_path}")

    train_model(str(dataset_path), test_size=args.test_size)


if __name__ == "__main__":
    main()
