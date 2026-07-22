"""
similarity.py
--------------
Calculates similarity score between
user preferences and courses.
"""


class SimilarityCalculator:

    def calculate_score(self, user, course):

        score = 0

        # Category
        if user["Category"] == course["Category"]:
            score += 40

        # Level
        if user["Level"] == course["Level"]:
            score += 20

        # Duration
        if user["Duration"] == course["Duration"]:
            score += 15

        # Language
        if user["Language"] == course["Language"]:
            score += 10

        # Price
        if user["Price"] == course["Price"]:
            score += 5

        # Rating
        if course["Rating"] >= user["Rating"]:
            score += 10

        return score