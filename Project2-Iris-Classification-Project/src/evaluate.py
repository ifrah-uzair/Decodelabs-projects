"""
File: evaluate.py

Purpose:
Evaluate the trained KNN model and save evaluation results.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

import os
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)


def evaluate_model(model, X_test, y_test):
    """
    Evaluate the trained model.
    """

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n" + "=" * 50)
    print(f"Accuracy: {accuracy:.2%}")
    print("=" * 50)

    # Classification Report
    report = classification_report(y_test, predictions)

    print("\nClassification Report:\n")
    print(report)

    print("\nConfusion Matrix:\n")
    print(confusion_matrix(y_test, predictions))

    # Create outputs folder
    os.makedirs("outputs", exist_ok=True)

    # Save Classification Report
    with open("outputs/classification_report.txt", "w") as file:
        file.write(report)

    print("\nClassification Report saved successfully!")

    # Create Confusion Matrix Image
    cm = confusion_matrix(y_test, predictions)

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=model.classes_
    )

    disp.plot(cmap="Blues")

    plt.title("Confusion Matrix")

    plt.savefig("outputs/confusion_matrix.png")

    plt.close()

    print("Confusion Matrix image saved successfully!")