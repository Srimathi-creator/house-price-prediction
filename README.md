<<<<<<< HEAD
# 🏠 House Price Prediction using Machine Learning

---

## 📌 1. Project Overview

This project aims to predict house prices using Machine Learning algorithms. The main objective is to analyze housing data and build predictive models that estimate property prices based on various features such as income, number of rooms, population, and location.

Two different algorithms are implemented and compared:

* Linear Regression
* Decision Tree Regressor

The project also includes data visualization, model evaluation, and comparison to identify the best-performing model.

---

## 🎯 2. Problem Statement

House price prediction is an important real-world problem in the real estate domain. The goal is to develop a machine learning model that can accurately predict house prices based on given input features.

---

## 📂 3. Project Structure

```
house-price-prediction/
│
├── src/
│   └── house_price.py
│
├── data/
│   └── house_price_500_samples.csv
│
├── outputs/
│   ├── barchart.png
│   ├── lr_plot.png
│   └── dt_plot.png
│
├── docs/
│   └── report.pdf
│
└── README.md
```

---

## 📊 4. Dataset Description

The dataset contains 500 samples with the following features:

* MedInc → Median income of households
* HouseAge → Age of the house
* AveRooms → Average number of rooms
* AveBedrms → Average number of bedrooms
* Population → Population in the area
* AveOccup → Average occupancy
* Latitude → Geographic location
* Longitude → Geographic location
* PRICE → Target variable (house price)

The dataset is stored in the `data` folder.

---

## 🛠️ 5. Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn

---

## ⚙️ 6. Workflow

The project follows these steps:

1. Data Collection
2. Data Loading using Pandas
3. Data Preprocessing
4. Feature Selection
5. Train-Test Split
6. Model Training
7. Prediction
8. Model Evaluation
9. Model Comparison
10. Visualization
11. Best Model Selection

---

## 🤖 7. Machine Learning Models Used

### 1. Linear Regression

* A statistical method used for predicting continuous values
* Assumes a linear relationship between input features and target

### 2. Decision Tree Regressor

* A tree-based model
* Splits data into smaller subsets based on feature values
* Handles non-linear relationships effectively

---

## 📈 8. Model Evaluation Metrics

The models are evaluated using:

* MAE (Mean Absolute Error)
* MSE (Mean Squared Error)
* R² Score (Coefficient of Determination)

---

## 📊 9. Output & Visualization

The following outputs are generated:

* Model comparison table
* Bar chart for MAE comparison (`barchart.png`)
* Scatter plot for Linear Regression (`lr_plot.png`)
* Scatter plot for Decision Tree (`dt_plot.png`)

All graphs are stored in the `outputs` folder.

---

## 🏆 10. Results

After evaluating both models:

* Decision Tree performed better than Linear Regression
* It achieved higher R² score and lower error values

---

## 💡 11. Real-World Applications

This project can be applied in:

* Real estate price estimation
* Property investment analysis
* Online housing platforms
* Financial decision-making

---

## 🚀 12. How to Run the Project

### Step 1: Install Dependencies

```
pip install pandas numpy scikit-learn matplotlib
```

### Step 2: Navigate to Source Folder

```
cd src
```

### Step 3: Run the Code

```
python house_price.py
```

---

## 📌 13. Future Improvements

* Use larger real-world datasets
* Add more advanced models (Random Forest, XGBoost)
* Deploy as a web application
* Add user input prediction system

---

## 👩‍💻 14. Author

**Name:** Srimathi S
**Course:** Computer Science
**Project Type:** Machine Learning Mini Project

---

## 📎 15. GitHub Repository

(Insert your GitHub repository link here)

---

## ✅ 16. Conclusion

This project successfully demonstrates how machine learning can be used to predict house prices. By comparing multiple models, we identified the best-performing algorithm and gained insights into the importance of data-driven decision-making.

---
=======
# House Price Prediction

This project predicts house prices using Machine Learning techniques.

## Algorithms Used
- Linear Regression
- Decision Tree

## Tools & Technologies
- Python
- Pandas
- Scikit-learn
- Matplotlib

## Description
The model is trained using the California Housing dataset to predict house prices based on features like income, house age, and location.

## Results
Decision Tree performed better with higher R2 score and lower error.

## How to Run
1. Install required libraries:
   pip install pandas numpy scikit-learn matplotlib

2. Run the program:
   python house_price.py
>>>>>>> 99986a55448c9061573b6a701c287cb06e8250a2
