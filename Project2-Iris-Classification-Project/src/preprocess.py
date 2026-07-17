"""
File: preprocess.py

Purpose:
Split dataset into training and testing sets.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

from sklearn.model_selection import train_test_split


def split_data(df):
    """
    Split dataset into features and target.
    """

    X = df.drop("species", axis=1)
    y = df["species"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test