# 🥗 Smart Nutrition Engine (AI Food Classifier)

**Internship Task:** PRODIGY_ML_05  
**Developer:** Rutwik Muley  
**Domain:** Machine Learning & Computer Vision  

---

## 📖 Project Overview
This project is an AI-powered "Smart Nutrition Assistant" developed for the Prodigy InfoTech Virtual Internship. Unlike standard image classifiers that simply label an image (e.g., "This is a burger"), this system goes a step further by implementing a **logic-based nutrition engine**.

It uses **Deep Learning (MobileNetV2)** to recognize food items from images and then queries an internal "Smart Engine" to calculate:
* 🔥 Calorie Estimation
* 📊 Macro-nutrient Breakdown (Proteins, Carbs, Fats)
* 🏆 **Dynamic Health Score** (0-100 rating based on ingredients)
* 📝 Health Verdict (e.g., "Balanced Choice" vs. "Indulgence")

---

## 🚀 Key Features (Innovation)
1.  **Transfer Learning Model:** Utilizes `MobileNetV2` pre-trained on ImageNet, fine-tuned on the **Food-11** dataset for high accuracy with lightweight performance.
2.  **Smart Nutrition Engine:** A custom Python module (`utils/nutrition_db.py`) that maps predicted class labels to detailed nutritional profiles.
3.  **Algorithmic Health Scoring:** Calculates a health score in real-time by penalizing sugar/saturated fats and rewarding protein/fiber.
4.  **Headless Visualization:** Designed for server-side stability, generating comprehensive "Nutrition Cards" as images (`.png`) without requiring a GUI window.

---

## 📂 Directory Structure
The project follows a professional modular architecture separating logic, assets, and application code.

```text
Prodigy_ML_Task05/
│
├── model/
│   ├── train.py               # Script to train the CNN model
│   └── food_model.h5          # Trained Model (Saved locally, not on Git)
│
├── utils/
│   ├── __init__.py
│   └── nutrition_db.py        # The "Smart Engine" (Database & Logic)
│
├── dataset/                   # (Ignored by Git)
│   ├── training/              # Food-11 Training Data
│   └── validation/            # Food-11 Validation Data
│
├── test_images/               # Sample images for testing
│   ├── burger.jpg
│   └── rice.jpg
│
├── app.py                     # Main Application (Inference)
├── requirements.txt           # Project Dependencies
└── README.md                  # Documentation
```

## 🛠️ Installation & Setup
1. Clone the Repository
    ```bash
    git clone <your-repo-url>
    cd Prodigy_ML_Task05
    ```

2. Install Dependencies
    Ensure you have Python 3.9+ installed.
    ```bash
    pip install -r requirements.txt
    ```

3. Setup the Model
    - Option A (Pre-trained): Place your `food_model.h5` file inside the `model/` folder.
    - Option B (Train from scratch):
        1. Download the `Food-11` dataset or any desired one (I used `Food-11` from `Kaggle`).
        2. Extract it into `dataset/training` and `dataset/validation`.
        3. Run: `python model/train.py`

---

## 💻 Usage
**Running the Application**
To test the AI on new images:
```bash
python app.py
```
1. The app will scan your folder for supported images (`.jpg`, `.png`, `.webp`).
2. Select an image by entering its number.
3. The system will generate a result file named `latest_prediction_result.png` containing the prediction and nutrition card.

![Result Banner](latest_prediction_result.png)

---

## 🧠 Model Details
- **Architecture**: MobileNetV2 (Feature Extractor) + Custom Dense Layers
- **Input Size**: 224x224 pixels
- **Optimizer**: Adam (Learning Rate: 0.001)
- **Loss Function**: Categorical Crossentropy
- **Accuracy: ~85% (Validation)** on Food-11

---

## 📜 License
This project is open-source and available under the MIT License.
