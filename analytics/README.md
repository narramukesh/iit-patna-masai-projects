# 🚢 Titanic Analytics Pipeline

## 📌 Project Overview

This project implements a complete **Analytics Pipeline** on the Titanic dataset using Python. The workflow starts with **Exploratory Data Analysis (EDA)** to understand and clean the data, followed by **Machine Learning** to predict passenger survival. It also includes handling missing values, outlier detection, feature analysis, model evaluation, hyperparameter tuning, class imbalance handling, regression analysis, and saving the final trained pipeline.

---

## 🎯 Objectives

- Load and inspect the Titanic dataset.
- Save the dataset as an offline CSV.
- Analyze dataset structure and missing values.
- Perform data cleaning and preprocessing.
- Detect outliers using the IQR method.
- Explore relationships between variables.
- Create meaningful visualizations.
- Standardize numerical features for EDA.
- Build multiple machine learning models.
- Compare model performance.
- Handle class imbalance using SMOTE.
- Tune model hyperparameters.
- Build a regression model.
- Save and reload the best machine learning pipeline.

---

## 🛠️ Tech Stack

- Python 3.13.7
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Imbalanced-learn (SMOTE)
- Joblib

---

## 📂 Project Structure

```text
iit_patna_masai_projects/
│
├── analytics/
│   ├── data/
│   │   ├── titanic.csv
│   │   └── titanic_cleaned.csv
│   │
│   ├── notebooks/
│   │   ├── 01_eda.ipynb
│   │   └── 02_modeling.ipynb
│   │
│   ├── images/
|   |     |── decision_tree.png
│   │     └── logistic_regression.png
│   │
│   ├── models/
│   │   └── best_random_forest_pipeline.joblib
│   │
│   └── README.md
│
├── data_pipeline/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Dataset

**Dataset:** Titanic Dataset

**Source:** Seaborn Built-in Dataset

The dataset contains passenger information collected from the Titanic disaster.

### Features

- Survived
- Passenger Class (Pclass)
- Sex
- Age
- SibSp
- Parch
- Fare
- Embarked
- Deck
- Adult Male
- Alone

---

# 📈 Part A – Exploratory Data Analysis (EDA)

## Dataset Profiling

Performed dataset inspection using:

- `head()`
- `tail()`
- `info()`
- `describe()`
- `shape`
- `columns`

---

## Missing Value Analysis

Calculated missing value percentages and handled missing data.

| Column | Technique Used |
|----------|----------------|
| Age | Median Imputation |
| Embarked | Mode Imputation |
| Deck | Dropped due to high missing percentage |

---

## Outlier Detection

Applied the IQR method to detect outliers in:

- Age
- Fare

---

## Statistical Analysis

Calculated:

- Mean
- Median
- Mode

Determined the distribution of Fare using these statistical measures.

---

## Bivariate Analysis

Computed survival rates based on:

- Sex
- Passenger Class
- Sex + Passenger Class

---

## Correlation Analysis

Generated a heatmap using:

- survived
- pclass
- age
- sibsp
- parch
- fare

Interpreted the strongest feature relationships.

---

## Data Visualization

Created multiple visualizations including:

- Histogram
- Box Plot
- Count Plot
- Scatter Plot
- Pair Plot
- Heatmap

Each visualization is accompanied by written interpretations.

---

## Standardization

Standardized:

- Age
- Fare

Verified that the transformed values have approximately:

- Mean = 0
- Standard Deviation = 1

---

# 🤖 Part B – Machine Learning

## Data Preprocessing

Implemented preprocessing using:

- SimpleImputer
- OneHotEncoder
- StandardScaler
- ColumnTransformer

---

## Train-Test Split

Performed a stratified train-test split to preserve class distribution.

---

## Classification Models

Built and evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

---

## Model Evaluation

Evaluated all models using:

- Confusion Matrix
- Accuracy
- Precision
- Recall
- F1 Score
- ROC Curve
- AUC Score

Compared all models in a single evaluation table.

---

## Class Imbalance Handling

Compared:

- Baseline Random Forest
- Random Forest with `class_weight="balanced"`
- Random Forest using SMOTE

---

## Hyperparameter Tuning

Optimized the Random Forest model using GridSearchCV.

Tuned parameters:

- n_estimators
- max_depth
- max_features

Reported the best parameter combination and OOB score.

---

## Regression Analysis

Predicted Fare using Linear Regression.

Evaluation metrics:

- MAE
- RMSE
- R² Score
- Adjusted R²

Generated a residual plot for analysis.

---

## Pipeline Saving

Saved the complete preprocessing and machine learning pipeline using Joblib.

Verified the saved pipeline by loading it and predicting on raw data.

---

# 📋 Key Insights

- Female passengers had a significantly higher survival rate than male passengers.
- First-class passengers were more likely to survive.
- Fare showed a positive relationship with survival.
- Age contained missing values and was imputed using the median.
- Deck contained a high percentage of missing values and was removed.
- Random Forest produced the best overall classification performance.
- SMOTE improved recall by balancing the training dataset.
- Hyperparameter tuning improved model performance.

---

# ▶️ How to Run

### Clone the Repository

```bash
git clone https://github.com/narramukesh/iit-patna-masai-projects.git
```

### Navigate to the Project

```bash
cd iit_patna_masai_projects
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Launch Jupyter Notebook

```bash
jupyter notebook
```

Run notebooks in order:

1. `analytics/notebooks/01_eda.ipynb`
2. `analytics/notebooks/02_modeling.ipynb`

---

# 📚 Learning Outcomes

Through this project, I learned:

- Data Cleaning
- Missing Value Handling
- Exploratory Data Analysis (EDA)
- Data Visualization
- Correlation Analysis
- Feature Engineering
- Machine Learning Pipelines
- Model Evaluation
- Class Imbalance Handling (SMOTE)
- Hyperparameter Tuning
- Regression Analysis
- Pipeline Deployment using Joblib

---

## 👨‍💻 Author

**Narra Mukesh**

GitHub: https://github.com/narramukesh