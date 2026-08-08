# 🚀 IIT PATNA × MASAI — PROJECT PORTFOLIO

<p align="center">

### 💻 Data Engineering • Data Analytics • Machine Learning • Generative AI

A collection of **hands-on, end-to-end projects** developed as part of the  
**IIT Patna × Masai learning program**.

<br>

<img src="https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?style=for-the-badge">
<img src="https://img.shields.io/badge/Data%20Analytics-Pandas-green?style=for-the-badge">
<img src="https://img.shields.io/badge/RAG-LangGraph-purple?style=for-the-badge">
<img src="https://img.shields.io/badge/Database-SQLite-lightgrey?style=for-the-badge">
<img src="https://img.shields.io/badge/API-FastAPI-teal?style=for-the-badge">
<img src="https://img.shields.io/badge/UI-Streamlit-red?style=for-the-badge">

</p>

---

# 🌟 ABOUT THIS REPOSITORY

This repository contains **three complete practical projects** covering the journey from:

> **Raw Data → Data Engineering → Data Analytics → Machine Learning → RAG → API → Application**

The projects demonstrate practical implementation of:

- 🐍 Python Programming
- 📚 Web Scraping
- 🔄 ETL & Data Pipelines
- 🧹 Data Cleaning
- 📊 Exploratory Data Analysis
- 🤖 Machine Learning
- ⚖️ Class Imbalance Handling
- 🔧 Hyperparameter Tuning
- 🧠 Retrieval-Augmented Generation
- 🔎 Semantic Search
- 🗄️ SQL & SQLite
- 🔌 REST APIs
- 🎨 Streamlit Applications
- 🐳 Docker
- 🧪 Jupyter Notebooks
- 🌐 Git & GitHub

---

# 🏆 PROJECT SHOWCASE

| # | Project | Category | Main Technologies |
|---|---|---|---|
| 🛒 **01** | **Zepto Support Assistant** | Generative AI / RAG | LangGraph • ChromaDB • FastAPI • Streamlit |
| 📊 **02** | **Titanic Analytics Pipeline** | Analytics / ML | Pandas • Scikit-learn • SMOTE • Joblib |
| 📚 **03** | **Books Data Pipeline** | Data Engineering | BeautifulSoup • Pandas • SQLite • SQL |

---

# 🗺️ COMPLETE PROJECT JOURNEY

```text
                         🚀 IIT PATNA × MASAI
                                │
                                ▼
                    ┌───────────────────────┐
                    │   DATA COLLECTION     │
                    │ Web Scraping / Files  │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │    DATA CLEANING      │
                    │ Transformation / EDA  │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │    DATA STORAGE       │
                    │ SQLite / CSV / Vector │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │    DATA ANALYSIS      │
                    │ Statistics / SQL / EDA│
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │ MACHINE LEARNING      │
                    │ Classification / Reg. │
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │      RAG / AI         │
                    │ Embeddings / Retrieval│
                    └───────────┬───────────┘
                                │
                                ▼
                    ┌───────────────────────┐
                    │    APPLICATION        │
                    │ API / UI / Deployment  │
                    └───────────────────────┘
```

---

# 📂 REPOSITORY STRUCTURE

```text
iit-patna-masai-projects/
│
├── 📄 README.md
├── 📄 requirements.txt
├── 📄 .gitignore
│
├── 📚 data_pipeline/
│   ├── main.py
│   ├── scraper.py
│   ├── database.py
│   ├── sql_queries.py
│   ├── books_data.csv
│   ├── books_data.db
│   ├── requirements.txt
│   └── README.md
│
├── 📊 analytics/
│   ├── data/
│   │   ├── titanic.csv
│   │   └── titanic_cleaned.csv
│   │
│   ├── notebooks/
│   │   ├── 01_eda.ipynb
│   │   └── 02_modeling.ipynb
│   │
│   ├── images/
│   │   ├── decision_tree.png
│   │   └── logistic_regression.png
│   │
│   ├── models/
│   │   └── best_random_forest_pipeline.joblib
│   │
│   ├── requirements.txt
│   └── README.md
│
└── 🛒 support_assistant/
    ├── apps/
    │   ├── api.py
    │   ├── embeddings.py
    │   ├── retriever.py
    │   ├── graph.py
    │   ├── llm.py
    │   ├── prompt.py
    │   └── ui.py
    │
    ├── docs/
    │   ├── doc_01.txt
    │   ├── doc_02.txt
    │   ├── doc_03.txt
    │   ├── doc_04.txt
    │   ├── doc_05.txt
    │   ├── doc_06.txt
    │   ├── doc_07.txt
    │   └── doc_08.txt
    │
    ├── chroma_db/
    ├── Dockerfile
    ├── main.py
    ├── requirements.txt
    └── README.md
```

---

# 🛒 01 — ZEPTO SUPPORT ASSISTANT

## 🤖 Retrieval-Augmented Generation Application

A policy-based **RAG Support Assistant** that answers customer questions using a collection of Zepto policy documents.

The system retrieves relevant information from the document collection and produces a grounded response based on the retrieved context.

### ⚡ Core Technologies

```text
FastAPI
   │
   ├── LangGraph
   │
   ├── ChromaDB
   │
   ├── Sentence Transformers
   │
   ├── Pydantic
   │
   └── Streamlit
```

---

## 🧠 RAG ARCHITECTURE

```text
                    👤 USER QUERY
                         │
                         ▼
                 ┌───────────────┐
                 │ Intent        │
                 │ Classification│
                 └───────┬───────┘
                         │
             ┌───────────┴───────────┐
             │                       │
             ▼                       ▼
      🛒 Policy Query          ❓ General Query
             │                       │
             ▼                       ▼
       🔎 Retriever           Direct Response
             │
             ▼
        🧠 Embedding
             │
             ▼
        🗄️ ChromaDB
             │
             ▼
     📄 Relevant Documents
             │
             ▼
      💬 Grounded Answer
```

---

## 🔹 DOCUMENT INGESTION

Policy documents are stored inside:

```text
support_assistant/docs/
```

The ingestion process is handled by:

```text
support_assistant/apps/embeddings.py
```

Each document is converted into a vector representation.

---

## 🔹 EMBEDDING MODEL

The project uses:

```text
all-MiniLM-L6-v2
```

The generated embeddings are stored in:

```text
ChromaDB
```

---

## 🔹 RETRIEVAL

When a user asks a question:

```text
User Query
     ↓
Convert Query → Embedding
     ↓
Similarity Search
     ↓
Retrieve Relevant Documents
     ↓
Pass Context to Answer Process
```

Retriever implementation:

```text
support_assistant/apps/retriever.py
```

---

## 🔹 LANGGRAPH WORKFLOW

The application uses LangGraph to control the workflow.

```text
                classify_intent
                      │
              ┌───────┴───────┐
              ▼               ▼
 retrieve_and_answer     direct_answer
              │               │
              ▼               ▼
        Policy Answer    Controlled Reply
```

Policy-related questions are sent through retrieval.

Non-policy questions receive a controlled response explaining that the assistant currently handles Zepto policy questions.

---

# 🤖 MOCK LLM MODE

The project supports an offline mode:

```text
MOCK_LLM=1
```

This means:

- ✅ No external LLM API required
- ✅ No API key required
- ✅ Deterministic intent classification
- ✅ Retrieval-based responses
- ✅ Suitable for offline execution

An optional real LLM integration can be enabled separately.

---

# 🔌 FASTAPI

Main endpoint:

```http
POST /ask
```

Example request:

```json
{
    "query": "What is the return policy?"
}
```

Example response:

```json
{
    "answer": "Based on the retrieved context: Returns & Refunds...",
    "sources": [
        "doc_02",
        "doc_05",
        "doc_06"
    ],
    "confidence": 1.0
}
```

---

# ▶️ RUN ZEPTO SUPPORT ASSISTANT

```bash
cd support_assistant

pip install -r requirements.txt

python apps/embeddings.py

uvicorn apps.api:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

In another terminal:

```bash
cd support_assistant

streamlit run apps/ui.py
```

---

# 🐳 DOCKER

Build:

```bash
docker build -t zepto-support .
```

Run:

```bash
docker run -p 7860:7860 zepto-support
```

---

## ✨ ZEPTO FEATURES

- 🧠 Retrieval-Augmented Generation
- 🔎 Semantic Search
- 🗄️ ChromaDB Vector Database
- 🔤 Sentence Transformer Embeddings
- 🔀 LangGraph Workflow
- 🔌 FastAPI REST API
- 🎨 Streamlit UI
- 📦 Pydantic Validation
- 🐳 Docker Support
- ⚡ Offline MOCK_LLM Mode
- 📄 Policy-based Question Answering

---

# 📊 02 — TITANIC ANALYTICS PIPELINE

## 🚢 Exploratory Data Analysis + Machine Learning

A complete analytics and machine learning pipeline built using the Titanic dataset.

The project covers:

```text
Data
 ↓
EDA
 ↓
Cleaning
 ↓
Feature Engineering
 ↓
Visualization
 ↓
Machine Learning
 ↓
Model Comparison
 ↓
SMOTE
 ↓
Hyperparameter Tuning
 ↓
Regression
 ↓
Model Persistence
```

---

# 📂 PROJECT STRUCTURE

```text
analytics/
│
├── data/
│   ├── titanic.csv
│   └── titanic_cleaned.csv
│
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_modeling.ipynb
│
├── images/
│   ├── decision_tree.png
│   └── logistic_regression.png
│
├── models/
│   └── best_random_forest_pipeline.joblib
│
├── requirements.txt
└── README.md
```

---

# 📈 EXPLORATORY DATA ANALYSIS

Notebook:

```text
analytics/notebooks/01_eda.ipynb
```

Dataset profiling includes:

```text
head()
tail()
info()
describe()
shape
columns
```

---

## 🧹 MISSING VALUE HANDLING

| Column | Technique |
|---|---|
| Age | Median Imputation |
| Embarked | Mode Imputation |
| Deck | Removed because of high missing percentage |

---

# 📦 OUTLIER DETECTION

The IQR method is used to identify potential outliers in:

- Age
- Fare

---

# 📊 STATISTICAL ANALYSIS

The project calculates:

- Mean
- Median
- Mode

---

# 📉 DATA VISUALIZATION

The project includes:

- 📊 Histograms
- 📦 Box Plots
- 📌 Count Plots
- 🔵 Scatter Plots
- 🔗 Pair Plots
- 🔥 Correlation Heatmaps

---

# ⚙️ STANDARDIZATION

Numerical features such as:

```text
Age
Fare
```

are standardized.

The transformed features are checked to verify approximately:

```text
Mean = 0
Standard Deviation = 1
```

---

# 🤖 MACHINE LEARNING

Notebook:

```text
analytics/notebooks/02_modeling.ipynb
```

---

## 🔧 PREPROCESSING PIPELINE

```text
Raw Data
   │
   ▼
SimpleImputer
   │
   ▼
OneHotEncoder
   │
   ▼
StandardScaler
   │
   ▼
ColumnTransformer
   │
   ▼
Machine Learning Model
```

---

# 🧠 CLASSIFICATION MODELS

The following models are trained and compared:

### 1️⃣ Logistic Regression

Baseline linear classification model.

### 2️⃣ Decision Tree

Tree-based model capable of learning non-linear relationships.

### 3️⃣ Random Forest

Ensemble model combining multiple decision trees.

---

# 📋 MODEL EVALUATION

Models are evaluated using:

| Metric | Purpose |
|---|---|
| Accuracy | Overall correctness |
| Precision | Correct positive predictions |
| Recall | Ability to identify positives |
| F1 Score | Balance of precision and recall |
| ROC Curve | Classification performance |
| AUC | Area under ROC curve |
| Confusion Matrix | Prediction breakdown |

---

# ⚖️ CLASS IMBALANCE

The project compares:

```text
Baseline Random Forest
          │
          ├── class_weight="balanced"
          │
          └── SMOTE
```

SMOTE is used to create a more balanced training dataset.

---

# 🔧 HYPERPARAMETER TUNING

Random Forest is optimized using:

```text
GridSearchCV
```

Parameters include:

```text
n_estimators
max_depth
max_features
```

---

# 📉 REGRESSION ANALYSIS

Linear Regression is used to predict:

```text
Fare
```

Evaluation metrics:

```text
MAE
RMSE
R² Score
Adjusted R²
```

A residual plot is also generated.

---

# 💾 MODEL PERSISTENCE

The best trained pipeline is saved using:

```text
Joblib
```

Model:

```text
analytics/models/best_random_forest_pipeline.joblib
```

The saved pipeline is then loaded and tested on raw data.

---

# 💡 TITANIC INSIGHTS

The analysis demonstrates that:

- 👩 Female passengers had a significantly higher survival rate.
- 🥇 First-class passengers had a higher probability of survival.
- 💷 Fare showed a positive relationship with survival.
- 🧹 Age required missing-value treatment.
- 🗑️ Deck was removed because of high missingness.
- 🌲 Random Forest provided strong overall classification performance.
- ⚖️ SMOTE was used to address class imbalance.
- 🔧 Hyperparameter tuning was used to improve model performance.

---

# ▶️ RUN TITANIC ANALYTICS

```bash
cd analytics

pip install -r requirements.txt

jupyter notebook
```

Run notebooks in this order:

```text
01_eda.ipynb
       ↓
02_modeling.ipynb
```

---

# 📚 03 — BOOKS DATA PIPELINE

## 🌐 Web Scraping + ETL + SQL + SQLite

An end-to-end Data Engineering project that collects book information from:

**Books to Scrape**

```text
https://books.toscrape.com/
```

The pipeline demonstrates:

```text
Web Scraping
     ↓
Data Cleaning
     ↓
Data Transformation
     ↓
SQLite Storage
     ↓
SQL Analysis
     ↓
Pandas Analysis
     ↓
CSV Export
```

---

# 📂 PROJECT STRUCTURE

```text
data_pipeline/
│
├── main.py
├── scraper.py
├── database.py
├── sql_queries.py
├── books_data.csv
├── books_data.db
├── requirements.txt
└── README.md
```

---

# 🕷️ WEB SCRAPING

The scraper collects information such as:

- 📖 Book Title
- 💷 Price
- ⭐ Rating
- 📦 Stock Availability
- 📚 Category

The pipeline:

- Scrapes multiple categories
- Handles pagination
- Produces 60+ book records

---

# 🧹 DATA CLEANING

The pipeline performs:

- Currency symbol removal
- Price conversion to numeric
- Rating conversion
- Stock conversion to Boolean
- Invalid value handling
- Invalid row removal where required

---

# 💷 CURRENCY CONVERSION

The project uses the fixed conversion rate:

```text
1 GBP = 105.50 INR
```

Generated fields:

```text
price_gbp
price_inr
```

---

# ⭐ RATING CONVERSION

| Rating | Numeric |
|---|---:|
| One | 1 |
| Two | 2 |
| Three | 3 |
| Four | 4 |
| Five | 5 |

---

# 🗄️ SQLITE DATABASE

Database:

```text
books_data.db
```

The database follows a normalized relational structure.

### Categories

```text
categories
├── id
└── category_name
```

### Books

```text
books
├── id
├── title
├── price_gbp
├── price_inr
├── rating
├── in_stock
└── category_id
```

`category_id` acts as a foreign key referencing the `categories` table.

---

# 🔍 SQL ANALYSIS

The project demonstrates:

```text
SELECT
WHERE
ORDER BY
LIMIT
DISTINCT
IN
BETWEEN
INNER JOIN
```

SQL results are:

```text
SQLite
  ↓
SQL Query
  ↓
Terminal Output
  ↓
Pandas DataFrame
```

SQL JOIN operations are also reproduced using:

```python
pd.merge()
```

---

# 📄 CSV OUTPUT

Generated file:

```text
books_data.csv
```

Important fields include:

```text
Title
Price
Rating
Stock
Category
price_gbp
price_inr
rating
in_stock
```

---

# 📊 SAMPLE DATA

| Title | Price | Rating | Category | Price INR |
|---|---:|---|---|---:|
| A Light in the Attic | £51.77 | Three | Poetry | 5461.74 |
| Tipping the Velvet | £53.74 | One | Historical Fiction | 5669.57 |
| Soumission | £50.10 | One | Fiction | 5285.55 |

---

# ▶️ RUN BOOKS DATA PIPELINE

```bash
cd data_pipeline

pip install -r requirements.txt

python main.py

python sql_queries.py
```

---

# 🛠️ COMPLETE TECHNOLOGY STACK

## 🐍 Programming

```text
Python
Modular Programming
Exception Handling
Virtual Environments
```

## 📚 Data Engineering

```text
Requests
BeautifulSoup4
Web Scraping
HTML Parsing
Pagination
ETL Pipelines
Data Transformation
```

## 📊 Data Analytics

```text
Pandas
NumPy
Matplotlib
Seaborn
Exploratory Data Analysis
Statistical Analysis
Correlation Analysis
Data Visualization
```

## 🤖 Machine Learning

```text
Scikit-learn
Logistic Regression
Decision Trees
Random Forest
Linear Regression
Train-Test Split
Cross Validation
GridSearchCV
SMOTE
Feature Scaling
Model Evaluation
Machine Learning Pipelines
Joblib
```

## 🧠 Artificial Intelligence

```text
Retrieval-Augmented Generation
Embeddings
Semantic Search
Vector Databases
LangGraph
Sentence Transformers
LLM Integration
```

## 🗄️ Databases

```text
SQLite
ChromaDB
SQL
Primary Keys
Foreign Keys
JOIN
```

## 🔌 Application Development

```text
FastAPI
REST APIs
Streamlit
Pydantic
Uvicorn
```

## 🐳 Deployment & Tools

```text
Docker
Git
GitHub
Jupyter Notebook
VS Code
Virtual Environments
```

---

# 📦 INSTALLATION

## 1️⃣ Clone Repository

```bash
git clone https://github.com/narramukesh/iit-patna-masai-projects.git
```

## 2️⃣ Enter Repository

```bash
cd iit-patna-masai-projects
```

## 3️⃣ Create Virtual Environment

### Windows

```powershell
python -m venv .venv
```

Activate:

```powershell
.venv\Scripts\Activate.ps1
```

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Each project also contains its own:

```text
requirements.txt
```

for project-specific dependencies.

---

# ⚡ QUICK START

## 🛒 Project 1 — Zepto Support Assistant

```bash
cd support_assistant

pip install -r requirements.txt

python apps/embeddings.py

uvicorn apps.api:app --reload
```

In another terminal:

```bash
cd support_assistant

streamlit run apps/ui.py
```

---

## 📊 Project 2 — Titanic Analytics

```bash
cd analytics

pip install -r requirements.txt

jupyter notebook
```

Run:

```text
01_eda.ipynb
02_modeling.ipynb
```

---

## 📚 Project 3 — Books Data Pipeline

```bash
cd data_pipeline

pip install -r requirements.txt

python main.py

python sql_queries.py
```

---

# 🔐 SECURITY

Sensitive information must **never** be committed to GitHub.

Do not commit:

```text
.env
API Keys
Passwords
Private Credentials
Tokens
Secrets
```

Recommended `.gitignore` entries:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

Generated databases, vector stores, and model artifacts should only be committed when they are intentionally required by the project.

---

# 🎯 SKILLS DEMONSTRATED

```text
                    💻 SOFTWARE & DATA SKILLS
                              │
          ┌───────────────────┼───────────────────┐
          ▼                   ▼                   ▼
     🐍 PYTHON           📊 ANALYTICS        🤖 AI / ML
          │                   │                   │
     Modular Code        EDA                 ML Models
     Exception Handling  Visualization       SMOTE
     Virtual Env         Statistics          GridSearchCV
          │                   │                   │
          └───────────────────┼───────────────────┘
                              ▼
                       🗄️ DATA ENGINEERING
                              │
                    ┌─────────┼─────────┐
                    ▼         ▼         ▼
                Scraping    SQLite     SQL
                    │         │         │
                    └─────────┼─────────┘
                              ▼
                         🧠 GENERATIVE AI
                              │
                    ┌─────────┼─────────┐
                    ▼         ▼         ▼
                   RAG    Embeddings  ChromaDB
                    │         │         │
                    └─────────┼─────────┘
                              ▼
                       🚀 APPLICATIONS
                              │
                    ┌─────────┼─────────┐
                    ▼         ▼         ▼
                 FastAPI  Streamlit   Docker
```

---

# 🎓 LEARNING OUTCOMES

Through these projects, I developed practical experience across the complete development lifecycle:

```text
📥 DATA COLLECTION
       ↓
🧹 DATA CLEANING
       ↓
🔄 DATA TRANSFORMATION
       ↓
🗄️ DATA STORAGE
       ↓
📊 DATA ANALYSIS
       ↓
🤖 MACHINE LEARNING
       ↓
📈 MODEL EVALUATION
       ↓
🧠 RAG / AI APPLICATIONS
       ↓
🔌 API DEVELOPMENT
       ↓
🎨 USER INTERFACE
       ↓
🐳 DEPLOYMENT
```

These projects strengthened my ability to combine individual technologies into **complete, practical, maintainable applications**.

---

# 🌟 WHAT THIS REPOSITORY SHOWS

### 📚 From Data Engineering...

```text
Books Data Pipeline
        │
        ├── Web Scraping
        ├── Data Cleaning
        ├── Pandas
        ├── SQLite
        └── SQL
```

### 📊 To Data Analytics & Machine Learning...

```text
Titanic Analytics Pipeline
        │
        ├── EDA
        ├── Visualization
        ├── Feature Engineering
        ├── Machine Learning
        ├── SMOTE
        ├── Hyperparameter Tuning
        └── Model Persistence
```

### 🧠 To Modern AI Applications...

```text
Zepto Support Assistant
        │
        ├── RAG
        ├── Embeddings
        ├── Semantic Search
        ├── ChromaDB
        ├── LangGraph
        ├── FastAPI
        ├── Streamlit
        └── Docker
```

---

# 🏅 PROJECT HIGHLIGHTS

| Project | Highlight |
|---|---|
| 📚 Books Data Pipeline | End-to-end ETL + Web Scraping + SQL |
| 📊 Titanic Analytics | EDA + ML + SMOTE + Hyperparameter Tuning |
| 🛒 Zepto Assistant | RAG + Vector Search + API + UI |
| 🗄️ Database | SQLite + ChromaDB |
| 🤖 AI | Embeddings + Semantic Retrieval + LangGraph |
| 🚀 Application | FastAPI + Streamlit |
| 🐳 Deployment | Docker |
| 🔧 Development | Git + GitHub + VS Code |

---

# 👨‍💻 AUTHOR

## **Narra Mukesh**

🎓 **Computer Science Engineering — Artificial Intelligence & Machine Learning**

📍 Hyderabad, Telangana, India

🔗 **GitHub:**  
https://github.com/narramukesh

---

# 🎓 IIT PATNA × MASAI

These projects were developed as part of the:

### **IIT Patna × Masai Learning Program**

The portfolio represents hands-on implementation across:

```text
Data Engineering
Data Analytics
Machine Learning
Artificial Intelligence
RAG Systems
SQL
Python
APIs
Databases
Web Scraping
Application Development
Deployment
```

---

# 🚀 FINAL SUMMARY

This repository represents my practical journey from **traditional data engineering to modern AI-powered applications**.

```text
📚 SCRAPE DATA
      ↓
🧹 CLEAN DATA
      ↓
🗄️ STORE DATA
      ↓
📊 ANALYZE DATA
      ↓
🤖 BUILD ML MODELS
      ↓
🧠 BUILD RAG SYSTEMS
      ↓
🔌 CREATE APIs
      ↓
🎨 BUILD USER INTERFACES
      ↓
🐳 DEPLOY APPLICATIONS
```

### ⭐ The goal of this repository is simple:

> **Learn → Build → Test → Deploy → Improve**

---

<p align="center">

## 🚀 Built with Python • Data • AI • Curiosity

### ⭐ Thanks for visiting this repository!

</p>