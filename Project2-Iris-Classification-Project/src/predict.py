"""
File: predict.py

Purpose:
Load the trained model and predict the Iris flower species.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

import joblib
import pandas as pd


def predict_species():
    """
    Predict the species of an Iris flower.
    """

    # Load saved model
    model = joblib.load("models/knn_model.pkl")

    print("\nEnter flower measurements:\n")

    try:
        sepal_length = float(input("Sepal Length (cm): "))
        sepal_width = float(input("Sepal Width (cm): "))
        petal_length = float(input("Petal Length (cm): "))
        petal_width = float(input("Petal Width (cm): "))

    except ValueError:
        print("\nInvalid input! Please enter numeric values only.")
        return

    sample = pd.DataFrame(
        [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)"
        ]
    )

    prediction = model.predict(sample)

    print("\n" + "=" * 40)
    print(f"Predicted Species: {prediction[0]}")
    print("=" * 40)


if __name__ == "__main__":
    predict_species()