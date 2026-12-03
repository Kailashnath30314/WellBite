import pandas as pd

menu_data = [
    {"dish": "Grilled Paneer Bowl", "category": "North Indian", "diet": "Veg", "high_protein": True, "calories": 420},
    {"dish": "Quinoa Chickpea Salad", "category": "Healthy", "diet": "Vegan", "high_protein": True, "calories": 350},
    {"dish": "Chicken Tikka Wrap", "category": "North Indian", "diet": "Non-Veg", "high_protein": True, "calories": 480},
    {"dish": "Oats Masala Idli", "category": "South Indian", "diet": "Veg", "high_protein": False, "calories": 290},
    {"dish": "Hyderabadi Veg Biryani", "category": "South Indian", "diet": "Veg", "high_protein": False, "calories": 610},
]

def recommend_dishes(diet_pref, max_calories=500, preferred_category=None):
    df = pd.DataFrame(menu_data)
    filtered = df[(df["diet"] == diet_pref) & (df["calories"] <= max_calories)].copy()
    if preferred_category:
        filtered["score"] = (filtered["category"] == preferred_category).astype(int) + filtered["high_protein"].astype(int)
    else:
        filtered["score"] = filtered["high_protein"].astype(int)
    return filtered.sort_values(by="score", ascending=False)["dish"].tolist()

if __name__ == "__main__":
    print("Recommended Dishes:", recommend_dishes(diet_pref="Veg", max_calories=450, preferred_category="North Indian"))
