# 🚢 Titanic Exploratory Data Analysis (EDA)

## 📌 Project Overview

This project performs **Exploratory Data Analysis (EDA)** on the **Titanic dataset** using Python. The objective is to understand the dataset, clean missing values, explore relationships between features, and visualize important patterns that influence passenger survival.

The project demonstrates the complete workflow of data analysis, from loading the dataset to generating meaningful visual insights.

---

## 🎯 Objectives

- Load and inspect the Titanic dataset.
- Understand the dataset structure and data types.
- Identify and handle missing values.
- Perform data cleaning and preprocessing.
- Explore relationships between numerical and categorical features.
- Generate meaningful visualizations.
- Extract useful insights from the data.

---

## 🛠️ Tech Stack

- **Python 3.13.7**
- **Jupyter Notebook**
- **Pandas**
- **NumPy**
- **Matplotlib**
- **Seaborn**

---

## 📂 Project Structure

```
iit_patna_masai_projects/
│
├── analytics/
│   ├── data/
│   │   └── titanic.csv
│   │
│   ├── notebooks/
│   │   └── 01_eda.ipynb
│   │
│   ├── images/
│   │
│   └── models/
│
├── data_pipeline/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

**Dataset:** Titanic Dataset

**Source:** Seaborn Built-in Dataset

The dataset contains passenger information from the Titanic disaster.

### Features

- Passenger Class (Pclass)
- Name
- Gender (Sex)
- Age
- SibSp (Siblings/Spouses)
- Parch (Parents/Children)
- Fare
- Embarked Port
- Deck
- Survival Status

---

# 📈 Exploratory Data Analysis

## 1️⃣ Data Understanding

- Loaded the Titanic dataset.
- Examined dataset structure using:
  - `head()`
  - `tail()`
  - `info()`
  - `describe()`
  - `shape`
  - `columns`

---

## 2️⃣ Missing Value Analysis

Checked missing values using:

```python
df.isnull().sum()
```

### Missing Data Handling

| Column | Technique Used |
|----------|----------------|
| Age | Filled using Median |
| Embarked | Filled using Mode |
| Deck | Dropped due to excessive missing values |

---

## 3️⃣ Data Visualization

The following visualizations were created using **Matplotlib** and **Seaborn**.

### 📌 Count Plot

Used to analyze categorical variables.

Examples:

- Survival Count
- Passenger Class Distribution
- Gender Distribution
- Embarkation Distribution

---

### 📌 Scatter Plot

Analyzed relationships between numerical variables.

Example:

- Age vs Fare

---

### 📌 Pair Plot

Compared multiple numerical features simultaneously.

Helps identify:

- Feature relationships
- Distributions
- Trends
- Outliers

---

### 📌 Correlation Heatmap

Generated a heatmap to understand the correlation among numerical features.

---

## 📋 Key Insights

- Female passengers had a higher survival rate than male passengers.
- First-class passengers had better survival chances.
- Younger passengers showed relatively higher survival rates.
- Fare was positively associated with passenger class.
- The **Deck** column contained many missing values and was removed.
- Missing values in **Age** and **Embarked** were handled using appropriate statistical methods.

---

## ▶️ How to Run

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

Open:

```
analytics/notebooks/01_eda.ipynb
```

Run all cells.

---

## 📸 Sample Visualizations

You can add screenshots of your plots here.

Example:

```
analytics/images/
```

- Heatmap
- Count Plot
- Scatter Plot
- Pair Plot

---

## 🚀 Future Improvements

- Feature Engineering
- Machine Learning Model
- Survival Prediction
- Model Evaluation
- Hyperparameter Tuning
- Model Deployment

---

## 📚 Learning Outcomes

Through this project, I learned:

- Data Cleaning
- Missing Value Handling
- Exploratory Data Analysis (EDA)
- Data Visualization
- Correlation Analysis
- Statistical Thinking
- Python Libraries for Data Analysis

---

## 👨‍💻 Author

**Narra Mukesh**

GitHub: https://github.com/narramukesh