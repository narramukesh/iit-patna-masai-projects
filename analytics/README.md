🚢 Titanic Analytics Pipeline
Project Overview
This module implements an end-to-end analytics and machine learning workflow using the Titanic dataset.

The workflow covers:

Data loading → Data inspection → Data cleaning → Exploratory Data Analysis → Visualization → Preprocessing → Classification → Model evaluation → Class imbalance handling → Hyperparameter tuning → Regression → Model saving

The module is implemented using Python and Jupyter notebooks.

Objectives
Load and inspect the Titanic dataset.

Save the dataset as an offline CSV.

Analyze dataset structure and missing values.

Clean and preprocess the data.

Detect outliers using the IQR method.

Perform statistical analysis.

Analyze relationships between variables.

Create visualizations.

Standardize numerical features.

Build classification models.

Compare model performance.

Handle class imbalance using SMOTE.

Tune Random Forest hyperparameters.

Build a regression model for Fare prediction.

Evaluate classification and regression models.

Save and reload the final trained machine learning pipeline.

Tech Stack
Python 3.13.7

Jupyter Notebook

Pandas

NumPy

Matplotlib

Seaborn

Scikit-learn

Imbalanced-learn

Joblib

Project Structure
iit_patna_masai_projects/
│
├── analytics/
│ ├── data/
│ │ ├── titanic.csv
│ │ └── titanic_cleaned.csv
│ │
│ ├── notebooks/
│ │ ├── 01_eda.ipynb
│ │ └── 02_modeling.ipynb
│ │
│ ├── images/
│ │ ├── decision_tree.png
│ │ └── logistic_regression.png
│ │
│ ├── models/
│ │ └── best_random_forest_pipeline.joblib
│ │
│ └── README.md
│
├── data_pipeline/
├── support_assistant/
├── requirements.txt
├── README.md
└── .gitignore

Dataset
Dataset: Titanic Dataset

Source: Seaborn built-in Titanic dataset.

The dataset contains passenger information and a target variable indicating whether each passenger survived.

Main Features
survived

pclass

sex

age

sibsp

parch

fare

embarked

deck

adult_male

alone

The classification target is:

survived

where:

0 = Did not survive

1 = Survived

Part A - Exploratory Data Analysis
The EDA implementation is available in:

analytics/notebooks/01_eda.ipynb

Dataset Profiling
The dataset is inspected using:

head()

tail()

info()

describe()

shape

columns

This provides information about the dataset structure, data types, statistical values, and missing data.

Missing Value Analysis
Missing values are analyzed and handled as follows:

Column	Technique
Age	Median imputation
Embarked	Mode imputation
Deck	Removed because of high missing percentage
This approach preserves useful observations while removing a column with excessive missing information.

Outlier Detection
The IQR method is used to identify potential outliers in:

Age

Fare

The analysis is documented in the EDA notebook.

Statistical Analysis
The project calculates:

Mean

Median

Mode

These statistics are used to understand the distribution of numerical variables, particularly Fare.

Bivariate Analysis
Survival rates are analyzed based on:

Sex

Passenger class

Sex and passenger class

These comparisons help identify relationships between passenger characteristics and survival.

Correlation Analysis
A correlation matrix and heatmap are generated using:

survived

pclass

age

sibsp

parch

fare

The relationships between numerical variables are interpreted in the notebook.

Data Visualization
The EDA includes:

Histogram

Box plot

Count plot

Scatter plot

Pair plot

Heatmap

Each visualization is accompanied by an interpretation in the notebook.

Standardization
Numerical features including Age and Fare are standardized.

The transformed values are checked to verify approximately:

Mean = 0

Standard Deviation = 1

Part B - Machine Learning
The machine learning implementation is available in:

analytics/notebooks/02_modeling.ipynb

Data Preprocessing
The preprocessing workflow uses:

SimpleImputer

OneHotEncoder

StandardScaler

ColumnTransformer

This ensures numerical and categorical features are appropriately processed before model training.

Train-Test Split
A stratified train-test split is used for classification so that the class distribution is preserved between the training and testing datasets.

Classification Models
The following models are implemented:

Logistic Regression

Decision Tree Classifier

Random Forest Classifier

Model Evaluation
The classification models are evaluated using:

Confusion Matrix

Accuracy

Precision

Recall

F1 Score

ROC Curve

AUC Score

The model results are compared using an evaluation table.

Class Imbalance Handling
The project compares:

Baseline Random Forest

Random Forest with class_weight="balanced"

Random Forest using SMOTE

SMOTE is applied to the training data to address class imbalance.

The approaches are compared using classification metrics, especially recall and F1 score.

Hyperparameter Tuning
Random Forest hyperparameters are optimized using GridSearchCV.

The following parameters are tuned:

n_estimators

max_depth

max_features

The best parameter combination and model performance are reported in the modeling notebook.

OOB Evaluation
Out-of-Bag evaluation is used where applicable with the Random Forest model.

The OOB score provides an additional estimate of model performance using observations not selected in an individual bootstrap sample.

Regression Analysis
A Linear Regression model is used to predict Fare.

The regression model is evaluated using:

MAE

RMSE

R²

Adjusted R²

A residual plot is generated to analyze prediction errors.

Model Saving
The final machine learning pipeline is saved using Joblib at:

analytics/models/best_random_forest_pipeline.joblib

The saved pipeline is reloaded and tested to verify that it can make predictions after being saved.

Key Insights
The analysis identifies the following major patterns:

Female passengers had a significantly higher survival rate than male passengers.

First-class passengers had a higher survival rate than lower passenger classes.

Fare showed a positive relationship with survival.

Age contained missing values and was handled using median imputation.

Embarked missing values were handled using mode imputation.

Deck had a high percentage of missing values and was removed.

Random Forest provided strong overall classification performance.

Class imbalance handling was evaluated using SMOTE and class weighting.

Random Forest hyperparameters were optimized using GridSearchCV.

Regression analysis was performed to predict Fare.

Important Output Files
The Analytics module contains:

analytics/data/titanic.csv

analytics/data/titanic_cleaned.csv

analytics/notebooks/01_eda.ipynb

analytics/notebooks/02_modeling.ipynb

analytics/images/decision_tree.png

analytics/images/logistic_regression.png

analytics/models/best_random_forest_pipeline.joblib

How to Run
Clone the Repository
git clone https://github.com/narramukesh/iit-patna-masai-projects.git

Navigate to the Project
cd iit-patna-masai-projects

Create a Virtual Environment
Windows PowerShell:

python -m venv .venv

Activate it:

.venv\Scripts\Activate.ps1

Install Dependencies
pip install -r requirements.txt

Launch Jupyter Notebook
jupyter notebook

Run the notebooks in this order:

analytics/notebooks/01_eda.ipynb

analytics/notebooks/02_modeling.ipynb

Recommended Execution Flow
01_eda.ipynb
↓
Data inspection and cleaning
↓
titanic_cleaned.csv
↓
02_modeling.ipynb
↓
Preprocessing
↓
Classification models
↓
Model evaluation
↓
Class imbalance handling
↓
Hyperparameter tuning
↓
Regression analysis
↓
best_random_forest_pipeline.joblib

Reproducibility
The complete analytics workflow is contained in the two notebooks.

Running 01_eda.ipynb performs the exploratory analysis and cleaning workflow.

Running 02_modeling.ipynb performs preprocessing, model training, evaluation, class imbalance handling, hyperparameter tuning, regression analysis, and model saving.

The cleaned dataset and trained model are stored in the analytics directory for reference and reproducibility.

Learning Outcomes
This project provided practical experience in:

Data loading

Data inspection

Data cleaning

Missing-value handling

Outlier detection

Exploratory Data Analysis

Statistical analysis

Data visualization

Correlation analysis

Feature preprocessing

Standardization

Machine learning pipelines

Classification

Model evaluation

Class imbalance handling

SMOTE

Random Forest

GridSearchCV

Regression

Residual analysis

Model persistence using Joblib

Related Project Modules
This Analytics module is part of the larger IIT Patna × Masai project repository.

The repository also contains:

Data Pipeline

Support Assistant

Each module demonstrates a different practical data, machine learning, and software engineering workflow.

Author
Narra Mukesh

Artificial Intelligence and Machine Learning

GitHub: https://github.com/narramukesh

