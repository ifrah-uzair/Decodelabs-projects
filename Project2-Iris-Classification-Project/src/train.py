"""
File: train.py

Purpose:
Train, evaluate, and save the KNN Classification Model.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

import os
import joblib

from src.data_loader import load_dataset
from src.preprocess import split_data
from src.evaluate import evaluate_model

from sklearn.neighbors import KNeighborsClassifier


def train_model():
    """
    Train the KNN classification model,
    evaluate it, and save the trained model.
    """

    # Load dataset
    df = load_dataset()

    # Split dataset
    X_train, X_test, y_train, y_test = split_data(df)

    # Create KNN model
    model = KNeighborsClassifier(n_neighbors=3)

    # Train model
    model.fit(X_train, y_train)

    # Evaluate model
    evaluate_model(model, X_test, y_test)

    # Create models folder if it doesn't exist
    os.makedirs("models", exist_ok=True)

    # Save trained model
    joblib.dump(model, "models/knn_model.pkl")

    print("\nModel saved successfully!")

    print("\n" + "=" * 50)
    print("Model trained successfully!")
    print("=" * 50)

    return model, X_test, y_test


if __name__ == "__main__":
    train_model()