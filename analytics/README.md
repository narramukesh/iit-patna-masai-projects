# 🚢 Titanic Analytics Pipeline

## 📌 Project Overview

This project implements a complete **Analytics Pipeline** on the Titanic dataset using Python and Scikit-learn. It begins with Exploratory Data Analysis (EDA), continues through data cleaning and visualization, and then builds multiple machine learning models for survival prediction. The project also includes hyperparameter tuning, class imbalance handling, a regression side-task, and model deployment using a saved pipeline.

The dataset is loaded once using Seaborn, saved as an offline CSV, and reused throughout the project.

---

# 🎯 Project Objectives

- Load and profile the Titanic dataset.
- Save the dataset as an offline CSV.
- Analyze and handle missing values.
- Perform Exploratory Data Analysis (EDA).
- Detect outliers using the IQR method.
- Analyze feature relationships using visualizations.
- Build multiple classification models.
- Compare model performance.
- Handle class imbalance.
- Perform hyperparameter tuning.
- Build a regression model.
- Save the best machine learning pipeline.

---

# 🛠️ Technologies Used

- Python 3.11
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Imbalanced-learn (SMOTE)
- Joblib

---

# 📂 Project Structure

```text
iit_patna_masai_projects/
│
├── analytics/
│   │
│   ├── data/
│   │     └── titanic.csv
│   │
│   ├── notebooks/
│   │     ├── 01_eda.ipynb
│   │     └── 02_modeling.ipynb
│   │
│   ├── images/
│   │
│   ├── models/
│   │     └── best_random_forest_pipeline.joblib
│   │
│   └── README.md
│
├── data_pipeline/
│
├── requirements.txt
│
└── .gitignore
```

---

# 📊 Dataset

**Dataset:** Titanic

**Source:** Seaborn Built-in Dataset

The dataset contains passenger information from the Titanic disaster.

Main features include:

- Survived
- Passenger Class
- Sex
- Age
- SibSp
- Parch
- Fare
- Embarked
- Deck
- Alone
- Adult Male

---

# 📈 Part A – Exploratory Data Analysis

## Dataset Profiling

Performed:

- head()
- tail()
- info()
- describe()
- shape
- columns

---

## Missing Value Analysis

Calculated missing percentage for every column.

### Missing Value Handling

| Column | Missing Percentage | Strategy |
|----------|-------------------|----------|
| Age | 19.87% | Median Imputation |
| Embarked | 0.22% | Drop Missing Rows |
| Deck | 77.22% | Dropped Column |

---

## Outlier Detection

Used the IQR method to detect outliers for:

- Age
- Fare

Reported:

- Number of outliers
- Lower Bound
- Upper Bound

---

## Statistical Analysis

Calculated:

- Mean
- Median
- Mode

Determined the distribution of Fare using:

- Mean
- Median
- Mode comparison

---

## Bivariate Analysis

Computed survival rate based on:

- Sex
- Passenger Class
- Sex + Passenger Class

---

## Correlation Analysis

Created a correlation matrix using:

- survived
- pclass
- age
- sibsp
- parch
- fare

Displayed the matrix using a heatmap and interpreted the strongest correlations.

---

## Data Visualization

Created multiple visualizations including:

- Count Plot
- Histogram
- Box Plot
- Scatter Plot
- Pair Plot
- Heatmap

Each visualization includes a written interpretation.

---

## Standardization

Performed exploratory standardization of:

- Age
- Fare

Verified transformed values have approximately:

- Mean = 0
- Standard Deviation = 1

---

# 🤖 Part B – Predictive Modeling

## Train-Test Split

Used a stratified train-test split to preserve the class distribution.

---

## Data Preprocessing

Implemented preprocessing using:

- SimpleImputer
- OneHotEncoder
- StandardScaler
- ColumnTransformer

All preprocessing steps were fitted only on the training data.

---

## Classification Models

Built the following models:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

---

## Decision Tree Visualization

Visualized the trained Decision Tree using:

- plot_tree()

---

## Model Evaluation

Evaluated each model using:

- Confusion Matrix
- Accuracy
- Precision
- Recall
- F1 Score
- ROC Curve
- AUC Score

Displayed the results in a comparison table.

---

# ⚖️ Class Imbalance Handling

Compared three approaches:

1. Baseline Random Forest
2. Random Forest with class_weight="balanced"
3. Random Forest trained using SMOTE

Compared:

- Precision
- Recall
- F1 Score

---

# 🔍 Hyperparameter Tuning

Optimized Random Forest using GridSearchCV.

Parameters tuned:

- n_estimators
- max_depth
- max_features

Reported:

- Best Parameters
- Cross Validation Score
- Out-of-Bag (OOB) Score

---

# 📈 Regression Task

Predicted Fare using Linear Regression.

Evaluation Metrics:

- MAE
- RMSE
- R² Score
- Adjusted R²

Generated a Residual Plot and analyzed heteroscedasticity.

---

# 💾 Model Saving

Saved the complete machine learning pipeline using Joblib.

Included:

- Preprocessing
- Encoding
- Scaling
- Trained Model

Reloaded the saved pipeline and verified predictions on raw data.

---

# 📊 Model Comparison

Classification Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- AUC

Regression Metrics:

- MAE
- RMSE
- R²
- Adjusted R²

---

# 🏆 Final Recommendation

Among all classification models, the tuned Random Forest Classifier achieved the best overall performance. Hyperparameter tuning improved the model, while SMOTE helped address class imbalance. The complete preprocessing and model pipeline was saved using Joblib, making it suitable for deployment on new raw data.

---

# ▶️ How to Run

## Clone Repository

```bash
git clone https://github.com/narramukesh/iit-patna-masai-projects.git
```

---

## Navigate to Analytics Folder

```bash
cd analytics
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate Environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Launch Jupyter Notebook

```bash
jupyter notebook
```

Run notebooks in order:

1. `01_eda.ipynb`
2. `02_modeling.ipynb`

---

# 📚 Learning Outcomes

This project demonstrates practical experience with:

- Exploratory Data Analysis
- Missing Value Handling
- Feature Engineering
- Data Visualization
- Machine Learning Pipelines
- Model Evaluation
- Class Imbalance Handling
- Hyperparameter Tuning
- Regression Analysis
- Pipeline Deployment

---

# 👨‍💻 Author

**Narra Mukesh**

GitHub: https://github.com/narramukesh