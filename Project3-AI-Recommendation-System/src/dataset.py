"""
dataset.py
-----------
This module is responsible for loading the course dataset.
"""

import pandas as pd


class CourseDataset:
    """Loads and manages the course dataset."""

    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        """Load the CSV dataset."""

        try:
            self.data = pd.read_csv(self.file_path)
            return self.data

        except FileNotFoundError:
            print("❌ Error: Dataset file not found.")
            return None

        except Exception as e:
            print(f"❌ Error: {e}")
            return None

    def display_dataset(self):
        """Display first 5 rows of dataset."""

        if self.data is not None:

            print("\nFirst 5 Courses\n")
            print(self.data.head())

            print("\n" + "=" * 60)
            print(f"Total Courses : {len(self.data)}")
            print("=" * 60)

        else:
            print("Dataset not loaded.")