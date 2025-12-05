import os
import sys
import numpy as np
# 1. FORCE NO GUI BACKEND (Must be before importing pyplot)
import matplotlib
matplotlib.use('Agg') 
import matplotlib.pyplot as plt

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Add current directory to path
sys.path.append(os.getcwd())
from utils.nutrition_db import NutritionEngine

# --- CONFIGURATION ---
MODEL_PATH = os.path.join('model', 'food_model.h5')
IMG_SIZE = (224, 224)

CLASSES = [
    'Bread', 'Dairy Product', 'Dessert', 'Egg', 'Fried Food',
    'Meat', 'Noodles/Pasta', 'Rice', 'Seafood', 'Soup', 'Vegetable/Fruit'
]

VALID_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')

def list_available_images():
    images = []
    search_paths = ['.', 'test_images'] 
    for path in search_paths:
        if os.path.exists(path):
            for file in os.listdir(path):
                if file.lower().endswith(VALID_EXTENSIONS):
                    images.append(os.path.join(path, file))
    return images

def main():
    print(f"[INFO] Loading Model from {MODEL_PATH}...")
    if not os.path.exists(MODEL_PATH):
        print(f"[ERROR] Model not found at {MODEL_PATH}.")
        return

    try:
        model = load_model(MODEL_PATH)
        engine = NutritionEngine()
        print("[INFO] System Ready.")
    except Exception as e:
        print(f"[ERROR] Failed to load model: {e}")
        return

    while True:
        print("\n" + "="*40)
        print("   AVAILABLE IMAGES   ")
        print("="*40)
        
        images = list_available_images()
        if not images:
            print("[WARN] No images found. Paste a .jpg/.webp file in this folder.")
        
        for idx, img in enumerate(images):
            print(f"[{idx + 1}] {img}")

        print("\n[Q] Quit")
        choice = input("Select image number: ").strip()

        if choice.lower() == 'q':
            break

        target_path = ""
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(images):
                target_path = images[idx]
            else:
                print("[ERROR] Invalid number.")
                continue
        elif os.path.exists(choice):
            target_path = choice
        else:
            print("[ERROR] Invalid selection.")
            continue

        print(f"[INFO] Processing {target_path}...")
        predict_and_save(model, engine, target_path)

def predict_and_save(model, engine, img_path):
    try:
        # Preprocess
        img = image.load_img(img_path, target_size=IMG_SIZE)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0

        # Predict
        preds = model.predict(img_array, verbose=0)
        pred_idx = np.argmax(preds)
        confidence = np.max(preds)
        pred_label = CLASSES[pred_idx]

        # Get Info
        info = engine.get_nutrition_info(pred_label)

        # Print to Console (Immediate Feedback)
        print("\n" + "-"*30)
        print(f"✅ PREDICTION: {info['food']}")
        print(f"📊 CONFIDENCE: {confidence:.1%}")
        print(f"📝 VERDICT:    {info['verdict']}")
        print("-" * 30)

        # Generate Image File
        save_visual_result(img_path, info, confidence)

    except Exception as e:
        print(f"[ERROR] Processing failed: {e}")

def save_visual_result(img_path, info, confidence):
    try:
        plt.figure(figsize=(12, 6))
        
        # Left: Image
        plt.subplot(1, 2, 1)
        plt.imshow(image.load_img(img_path))
        plt.axis('off')
        plt.title(f"AI Prediction: {info['food']}\nConf: {confidence:.1%}")

        # Right: Info Card
        plt.subplot(1, 2, 2)
        plt.axis('off')
        
        if info['health_score'] > 75: box_color = '#d4edda'
        elif info['health_score'] > 50: box_color = '#fff3cd'
        else: box_color = '#f8d7da'

        text_str = (
            f"🥗 SMART NUTRITION ENGINE 🥗\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"Item: {info['food']}\n"
            f"Energy: {info['calories']}\n\n"
            f"📊 MACROS:\n"
            f"  • Protein: {info['macros']['protein']}\n"
            f"  • Carbs:   {info['macros']['carbs']}\n"
            f"  • Fats:    {info['macros']['fats']}\n\n"
            f"🏆 HEALTH SCORE: {info['health_score']}/100\n"
            f"📝 VERDICT: {info['verdict']}"
        )

        plt.text(0.05, 0.5, text_str, fontsize=12, fontfamily='monospace',
                 bbox=dict(facecolor=box_color, alpha=0.5, boxstyle='round,pad=1'))
        
        # SAVE INSTEAD OF SHOW
        output_filename = "latest_prediction_result.png"
        plt.tight_layout()
        plt.savefig(output_filename)
        plt.close() # Close memory to prevent leaks
        
        print(f"💾 RESULT SAVED AS: {output_filename}")
        print(f"👉 Open the file '{output_filename}' to see the visualization.")
        print("="*40)

    except Exception as e:
        print(f"[ERROR] Visualization failed: {e}")

if __name__ == "__main__":
    main()