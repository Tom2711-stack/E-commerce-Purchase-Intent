from pathlib import Path

import pandas as pd


def load_dataset() -> pd.DataFrame:
    """Load the e-commerce session dataset."""

    project_dir = Path(__file__).resolve().parent.parent
    dataset_path = project_dir / "dataset" / "ecommerce_sessions.csv"

    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_path}")

    return pd.read_csv(dataset_path)


def load_data_dictionary() -> pd.DataFrame:
    """Load the dataset column descriptions."""

    project_dir = Path(__file__).resolve().parent.parent
    dictionary_path = project_dir / "dataset" / "data_dictionary.csv"

    if not dictionary_path.exists():
        raise FileNotFoundError(f"Data dictionary not found: {dictionary_path}")

    return pd.read_csv(dictionary_path)
