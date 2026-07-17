"""
File: eda.py

Purpose:
Perform Exploratory Data Analysis (EDA) on the Iris dataset.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.data_loader import load_dataset


def perform_eda():
    """
    Perform exploratory data analysis on the Iris dataset.
    """

    # Load dataset
    df = load_dataset()

    print("\n" + "=" * 60)
    print("FIRST 5 ROWS")
    print("=" * 60)
    print(df.head())

    print("\n" + "=" * 60)
    print("DATASET INFORMATION")
    print("=" * 60)
    df.info()

    print("\n" + "=" * 60)
    print("STATISTICAL SUMMARY")
    print("=" * 60)
    print(df.describe())

    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)
    print(df.isnull().sum())

    print("\n" + "=" * 60)
    print("CLASS DISTRIBUTION")
    print("=" * 60)
    print(df["species"].value_counts())

    # Create outputs folder
    os.makedirs("outputs", exist_ok=True)

    # -------------------------------
    # Species Distribution
    # -------------------------------

    plt.figure(figsize=(6, 4))

    df["species"].value_counts().plot(kind="bar")

    plt.title("Species Distribution")
    plt.xlabel("Species")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("outputs/species_distribution.png")

    plt.close()

    print("\nSpecies Distribution graph saved successfully!")

    # -------------------------------
    # Correlation Heatmap
    # -------------------------------

    plt.figure(figsize=(8, 6))

    numeric_df = df.drop("species", axis=1)

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="Blues"
    )

    plt.title("Feature Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("outputs/correlation_heatmap.png")

    plt.close()

    print("Correlation Heatmap saved successfully!")

    # -------------------------------
    # Pair Plot
    # -------------------------------

    pair_plot = sns.pairplot(
        df,
        hue="species"
    )

    pair_plot.figure.savefig("outputs/pairplot.png")

    plt.close()

    print("Pair Plot saved successfully!")

    # -------------------------------
    # Box Plot
    # -------------------------------

    plt.figure(figsize=(10, 6))

    numeric_df.boxplot()

    plt.title("Feature Box Plot")

    plt.tight_layout()

    plt.savefig("outputs/boxplot.png")

    plt.close()

    print("Box Plot saved successfully!")


if __name__ == "__main__":
    perform_eda()