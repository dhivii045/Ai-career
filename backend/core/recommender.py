from typing import List, Dict

class Recommender:
    def __init__(self):
        # In a real app, this would load from a database or use a model
        self.learning_paths = {
            "python": [
                {"title": "Python Basics", "type": "course", "duration": "4h"},
                {"title": "Data Structures", "type": "course", "duration": "6h"},
                {"title": "Build a Simple App", "type": "project", "difficulty": "Beginner"}
            ],
            "data_science": [
                {"title": "NumPy & Pandas", "type": "course", "duration": "5h"},
                {"title": "Data Visualization", "type": "course", "duration": "4h"}
            ],
            "web_dev": [
                {"title": "HTML/CSS", "type": "course", "duration": "5h"},
                {"title": "React Basics", "type": "course", "duration": "8h"}
            ]
        }

    def get_recommendations(self, user_interests: List[str]) -> List[Dict]:
        recommendations = []
        for interest in user_interests:
            key = interest.lower()
            if key in self.learning_paths:
                recommendations.extend(self.learning_paths[key])
        
        # Default fallback
        if not recommendations:
             recommendations.append({"title": "Introduction to Computer Science", "type": "course", "duration": "10h"})
             
        return recommendations[:5]

recommender = Recommender()
