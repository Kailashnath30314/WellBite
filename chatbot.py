from recommendation import recommend_dishes

def wellbite_chatbot(user_message):
    msg = user_message.lower()

    if "vegan" in msg:
        diet = "Vegan"
    elif "non-veg" in msg or "chicken" in msg:
        diet = "Non-Veg"
    else:
        diet = "Veg"

    max_cal = 450 if ("low calorie" in msg or "diet" in msg or "light" in msg) else 650

    category = None
    if "north indian" in msg:
        category = "North Indian"
    elif "south indian" in msg:
        category = "South Indian"
    elif "healthy" in msg or "salad" in msg:
        category = "Healthy"

    suggestions = recommend_dishes(diet_pref=diet, max_calories=max_cal, preferred_category=category)
    if not suggestions:
        return "Sorry, I couldn't find an exact match for those dietary conditions. Try relaxing your calorie limit!"
    return f"Based on your preferences ({diet}, <= {max_cal} kcal), I recommend: {', '.join(suggestions)}."

if __name__ == "__main__":
    print(wellbite_chatbot("Suggest a low calorie veg north indian meal"))
