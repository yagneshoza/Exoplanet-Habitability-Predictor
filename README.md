# 🌌 Exoplanet Habitability Predictor

This project explores the habitability of exoplanets using various machine learning models. It classifies exoplanets as **habitable** or **non-habitable** based on planetary and stellar characteristics.

---

## 📁 Project Structure

```
Exoplanet Habitability Predictor/
├── data/
│   ├── raw/
│   │   └── Exoplanet_Raw.csv
│   └── processed/
│       └── Exoplanet_Processed.csv
├── images/
│   ├── Combined ROC Curves.png
│   ├── Decision Tree ROC Curve.png
│   ├── Logistic Regression ROC Curve.png
│   └── Random Forest ROC Curve.png
├── notebooks/
│   ├── data_explore.ipynb
│   ├── process_data.ipynb
│   ├── Logistic Regression Model.ipynb
│   ├── Decision Trees Model.ipynb
│   └── Random Forest.ipynb
├── src/
│   └── pipeline.py
```

---

## 🪐 Dataset

- **Source:** Simulated exoplanet dataset inspired by NASA Exoplanet Archive.
- **Raw Data:** `data/raw/Exoplanet_Raw.csv`
- **Processed Data:** Cleaned dataset in `data/processed/Exoplanet_Processed.csv`

---

## 🌍 Habitability Criteria

A planet was classified as **"Habitable"** if it satisfied all of the following:
- **Planetary Equilibrium Temperature (`pl_eqt`)** between **255 K and 350 K**
- **Planet Radius (`pl_rade`)** between **0.5 and 2.0 Earth radii**
- **Stellar Effective Temperature (`st_teff`)** between **4000 K and 7000 K**

These thresholds reflect Earth-like conditions that support the potential for surface liquid water.

---

## 🔍 Exploratory Data Analysis

Key insights include:
- Most planets are outside the habitable zone.
- Class imbalance: very few planets are marked habitable.
- Some features (e.g. `pl_eqt`, `pl_rade`, `st_teff`) strongly influence habitability.

📊 Log-scaled histogram of `pl_eqt` with Earth markers (255K and 288K) helped visualize clustering.

---

## 🧠 Models Used

### 1. Logistic Regression
- Baseline model.
- Good linear separability.
- ROC curve and confusion matrix generated.

### 2. Decision Tree Classifier
- `class_weight='balanced'` used for imbalance.
- Captures feature-based thresholds effectively.
- Overfit risk mitigated with pruning and analysis.

### 3. Random Forest Classifier
- Best performance overall.
- Aggregates decision trees to reduce overfitting.
- Highest AUC and generalizability.

---

## 📊 Visualizations

### 📈 ROC Curve Comparisons
- All models evaluated using ROC curves.
- Combined ROC curve below:

![Combined ROC Curve](images/Combined%20ROC%20Curves.png)

### 📌 Individual Model ROC Curves
- [x] Logistic Regression: `images/Logistic Regression ROC Curve.png`
- [x] Decision Tree: `images/Decision Tree ROC Curve.png`
- [x] Random Forest: `images/Random Forest ROC Curve.png`

---

## 🛠️ Pipeline Overview

Located in `src/pipeline.py`, this script provides utility functions for:

### 🔹 Auto-loading Exoplanet CSV Files
The `auto_load_csv_with_header()` function dynamically identifies the header line by scanning for the line starting with `pl_name`. This ensures compatibility with raw data files that may have inconsistent formatting or metadata lines at the top.

### 🔹 Data Cleaning
The `clean_csv_data()` function:
- Drops columns with more than 50% missing values.
- Removes rows with any missing values.
- Standardizes column names to lowercase, replacing spaces with underscores.

These functions help create a robust preprocessing pipeline before performing model training and evaluation in your Jupyter notebooks.

---

📚 Notebooks Overview 

| Notebook                      | Purpose                                                                                   |
|------------------------------|-------------------------------------------------------------------------------------------|
| `data_explore.ipynb`         | Performs exploratory data analysis (EDA), visualizing distributions and value counts.     |
| `process_data.ipynb`         | Loads raw CSV, detects custom header, cleans dataset, drops sparse columns, and exports processed CSV. |
| `Logistic Regression Model.ipynb` | Implements logistic regression with balanced class weights, evaluates performance, plots confusion matrix and ROC curve. |
| `Decision Trees Model.ipynb` | Trains and evaluates a Decision Tree Classifier. Includes metrics, feature usage, and model visualization. |
| `Random Forest.ipynb`        | Uses a Random Forest Classifier, shows feature importances, evaluates predictions, and generates ROC curve. |


---

## 📌 Future Work

- Add feature explanations using SHAP values.
- Expand dataset with external sources.
- Include a Streamlit or Flask UI for interactive prediction.

---

## 🙌 Acknowledgements

- Inspired by NASA's Exoplanet Archive.
- Astrobiological thresholds based on Earth analogs.

---

## 🔗 Author & Links

Made with 🪐 and 🚀 by Yagnesh Oza

> _"We are made of starstuff."_ – Carl Sagan
