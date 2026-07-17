"""
File: data_loader.py

Purpose:
Load the Iris dataset, save it as CSV (if it doesn't exist),
and return a Pandas DataFrame.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

import os
import pandas as pd
from sklearn.datasets import load_iris


def load_dataset():
    """
    Load Iris dataset from scikit-learn,
    save it as CSV (if needed),
    and return a Pandas DataFrame.
    """

    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    csv_path = os.path.join("data", "iris.csv")

    # If CSV already exists, load it
    if os.path.exists(csv_path):
        return pd.read_csv(csv_path)

    # Load dataset from sklearn
    iris = load_iris()

    # Convert to DataFrame
    df = pd.DataFrame(
        iris.data,
        columns=iris.feature_names
    )

    # Add target labels
    df["species"] = [
        iris.target_names[i] for i in iris.target
    ]

    # Save CSV
    df.to_csv(csv_path, index=False)

    return df