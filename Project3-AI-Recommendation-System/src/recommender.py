"""
recommender.py
---------------
Generates course recommendations based on user preferences.
"""

from src.similarity import SimilarityCalculator


class RecommendationEngine:

    def __init__(self, dataset):
        self.dataset = dataset
        self.calculator = SimilarityCalculator()

    def recommend_courses(self, user_preferences):

        recommendations = []

        for _, course in self.dataset.iterrows():

            score = self.calculator.calculate_score(
                user_preferences,
                course
            )

            recommendations.append({
                "Course": course["Course"],
                "Category": course["Category"],
                "Level": course["Level"],
                "Duration": course["Duration"],
                "Price": course["Price"],
                "Rating": course["Rating"],
                "Score": score
            })

        recommendations.sort(
            key=lambda x: x["Score"],
            reverse=True
        )

        return recommendations[:5]