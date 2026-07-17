"""
File: main.py

Purpose:
Main entry point for the Iris Classification Project.

Author:
Ifrah Uzair

Project:
Iris Classification Project
"""

from src.eda import perform_eda
from src.train import train_model
from src.predict import predict_species


def main():

    while True:

        print("\n" + "=" * 50)
        print("      IRIS CLASSIFICATION PROJECT")
        print("=" * 50)

        print("1. Perform Exploratory Data Analysis (EDA)")
        print("2. Train Machine Learning Model")
        print("3. Predict Iris Species")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            perform_eda()

        elif choice == "2":
            train_model()

        elif choice == "3":
            predict_species()

        elif choice == "4":
            print("\nThank you for using the project.")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()