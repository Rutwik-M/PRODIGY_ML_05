import json

class NutritionEngine:
    def __init__(self):
        # UPDATED DATABASE: Matches Food-11 Classes
        self.food_db = {
            # Penalize bread slightly
            'bread': {'cal': 265, 'prot': 9, 'carb': 49, 'fat': 5, 'sugar': 5}, 
            'dairy_product': {'cal': 120, 'prot': 8, 'carb': 10, 'fat': 8, 'sugar': 10},
            'dessert': {'cal': 450, 'prot': 4, 'carb': 65, 'fat': 25, 'sugar': 45},
            'egg': {'cal': 155, 'prot': 13, 'carb': 1, 'fat': 11, 'sugar': 0},
            # "Fried Food" covers fries/chicken - High fat
            'fried_food': {'cal': 500, 'prot': 15, 'carb': 45, 'fat': 30, 'sugar': 2},
            'meat': {'cal': 300, 'prot': 26, 'carb': 0, 'fat': 20, 'sugar': 0},
            'noodles-pasta': {'cal': 220, 'prot': 8, 'carb': 40, 'fat': 3, 'sugar': 1},
            'rice': {'cal': 130, 'prot': 2, 'carb': 28, 'fat': 0, 'sugar': 0},
            'seafood': {'cal': 120, 'prot': 22, 'carb': 0, 'fat': 3, 'sugar': 0},
            'soup': {'cal': 90, 'prot': 5, 'carb': 12, 'fat': 3, 'sugar': 2},
            'vegetable-fruit': {'cal': 60, 'prot': 2, 'carb': 15, 'fat': 0, 'sugar': 8},
            'default': {'cal': 250, 'prot': 10, 'carb': 30, 'fat': 10, 'sugar': 5}
        }

    def get_nutrition_info(self, food_label):
        # Normalize label (handle dashes or spaces)
        key = food_label.lower().replace("/", "-").replace(" ", "_")
        
        # Fuzzy match to find the key in our DB
        if key not in self.food_db:
            for db_key in self.food_db:
                if db_key in key or key in db_key:
                    key = db_key
                    break
        
        data = self.food_db.get(key, self.food_db['default'])
        
        # --- HEALTH SCORE ALGORITHM ---
        score = 100
        score -= (data['sugar'] * 2.5)  # Sugar is bad
        score -= (data['fat'] * 1.5)    # Fat is bad
        score -= (data['carb'] * 0.5)   # Carbs lower score slightly
        score += (data['prot'] * 2.0)   # Protein is good
        
        # Penalties for specific "junk" categories
        if key in ['bread', 'dessert', 'fried_food']:
            score -= 10 

        score = max(0, min(100, int(score)))
        
        # --- VERDICT LOGIC ---
        if score > 80: verdict = "Superfood 🌟"
        elif score > 60: verdict = "Balanced Choice ✅"
        elif score > 40: verdict = "Moderate ⚖️"
        else: verdict = "Indulgence (Eat sparingly) ⚠️"

        return {
            "food": food_label.replace("_", " ").title(),
            "calories": f"{data['cal']} kcal",
            "macros": {
                "protein": f"{data['prot']}g",
                "carbs": f"{data['carb']}g",
                "fats": f"{data['fat']}g"
            },
            "health_score": score,
            "verdict": verdict  # <--- THIS KEY WAS MISSING IN YOUR OLD FILE
        }