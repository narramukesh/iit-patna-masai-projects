# 🚀 IIT Patna × Masai Projects

A comprehensive collection of projects completed as part of the **IIT Patna × Masai** program.

This repository contains three major projects covering **Data Engineering, Data Analytics, Machine Learning, Retrieval-Augmented Generation (RAG), Web Scraping, SQL, Databases, APIs, and Application Development**.

---

# 📌 Projects

| # | Project | Main Technologies |
|---|---|---|
| 1 | 🛒 Zepto Support Assistant | RAG, LangGraph, ChromaDB, FastAPI, Streamlit |
| 2 | 📊 Titanic Analytics Pipeline | Python, Pandas, EDA, Machine Learning, SMOTE |
| 3 | 📚 Books Data Pipeline | Web Scraping, Pandas, SQLite, SQL |

---

# 📂 Repository Structure

```text
iit-patna-masai-projects/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data_pipeline/
│   ├── main.py
│   ├── scraper.py
│   ├── database.py
│   ├── sql_queries.py
│   ├── books_data.csv
│   ├── books_data.db
│   ├── requirements.txt
│   └── README.md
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
│   │   ├── decision_tree.png
│   │   └── logistic_regression.png
│   │
│   ├── models/
│   │   └── best_random_forest_pipeline.joblib
│   │
│   ├── requirements.txt
│   └── README.md
│
└── support_assistant/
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

🛒 Project 1 — Zepto Support Assistant
Overview

The Zepto Support Assistant is a Retrieval-Augmented Generation (RAG) based application designed to answer customer questions related to Zepto policies.

The system retrieves relevant information from a collection of policy documents and generates grounded responses based only on the retrieved context.

The application uses:

FastAPI
LangGraph
ChromaDB
Sentence Transformers
Streamlit
Pydantic
Uvicorn

The project supports an offline MOCK_LLM mode, making it possible to run the application without an external LLM API key.

🧠 RAG Architecture
User Query
    │
    ▼
Intent Classification
    │
    ├───────────────┐
    │               │
    ▼               ▼
Policy Query    General Query
    │               │
    ▼               ▼
Retriever       Direct Answer
    │
    ▼
ChromaDB
    │
    ▼
Relevant Documents
    │
    ▼
Grounded Response
🔹 Step 1 — Document Ingestion

Policy documents are stored inside:

support_assistant/docs/

The documents are loaded and processed by:

support_assistant/apps/embeddings.py

Each document is converted into an embedding.

🔹 Step 2 — Embeddings

The project uses the Sentence Transformer model:

all-MiniLM-L6-v2

The generated embeddings are stored in ChromaDB.

🔹 Step 3 — Retrieval

When the user asks a question:

The query is converted into an embedding.
ChromaDB performs similarity search.
The most relevant documents are retrieved.
The retrieved context is passed to the answer-generation process.

The retriever is implemented in:

support_assistant/apps/retriever.py
🔹 Step 4 — LangGraph

The application uses LangGraph to control the workflow.

The major stages include:

classify_intent
        │
        ├── retrieve_and_answer
        │
        └── direct_answer

Policy-related questions are routed to the retrieval pipeline.

Non-policy questions receive a controlled response explaining that the assistant only handles Zepto policy questions.

🤖 MOCK_LLM Mode

The project supports an offline mode:

MOCK_LLM=1

In this mode:

No external LLM API is required.
Intent classification uses deterministic logic.
Responses are generated using the retrieved context.
The project can run without an API key.

An optional real LLM integration can be enabled separately.

🔌 FastAPI API

The main API endpoint is:

POST /ask

Example request:

{
    "query": "What is the return policy?"
}

Example response:

{
    "answer": "Based on the retrieved context: Returns & Refunds...",
    "sources": [
        "doc_02",
        "doc_05",
        "doc_06"
    ],
    "confidence": 1.0
}
▶️ Running the Zepto Support Assistant
Navigate to the project:

cd support_assistant

Install dependencies:

pip install -r requirements.txt

Generate embeddings:

python apps/embeddings.py

Start the FastAPI server:

uvicorn apps.api:app --reload

Open the API documentation:

http://127.0.0.1:8000/docs

Run the Streamlit interface:

streamlit run apps/ui.py
🐳 Docker

Build the Docker image:

docker build -t zepto-support .

Run the container:

docker run -p 7860:7860 zepto-support
✨ Zepto Support Assistant Features
Retrieval-Augmented Generation architecture
Offline RAG pipeline
ChromaDB vector search
Sentence Transformer embeddings
LangGraph workflow
FastAPI REST API
Streamlit interface
Structured JSON responses
Pydantic validation
Docker support
MOCK_LLM support
Policy-based question answering
📊 Project 2 — Titanic Analytics Pipeline
Overview

The Titanic Analytics Pipeline is a complete data analytics and machine learning project based on the Titanic dataset.

The project begins with Exploratory Data Analysis (EDA), followed by data cleaning, feature engineering, visualization, machine learning model development, model comparison, class imbalance handling, hyperparameter tuning, regression analysis, and model persistence.

🎯 Objectives

The project focuses on:

Loading and inspecting the Titanic dataset
Creating an offline dataset
Exploratory Data Analysis
Missing value analysis
Data cleaning
Outlier detection
Statistical analysis
Data visualization
Feature preprocessing
Machine learning
Model comparison
Class imbalance handling
Hyperparameter tuning
Regression analysis
Saving and loading trained pipelines

📂 Titanic Project Structure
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
📈 Exploratory Data Analysis

The first notebook performs detailed exploratory data analysis.

Notebook:

analytics/notebooks/01_eda.ipynb
Dataset Profiling

The following operations are performed:

head()
tail()
info()
describe()
shape
columns
Missing Value Analysis

Missing values are analyzed and handled using appropriate preprocessing techniques.

Column	Technique
Age	Median Imputation
Embarked	Mode Imputation
Deck	Removed because of high missing percentage
Outlier Detection

The IQR method is used to identify potential outliers in:

Age
Fare
Statistical Analysis

The project calculates:

Mean
Median
Mode

The distribution of important numerical variables is analyzed.

Bivariate Analysis

Survival rates are analyzed based on:

Sex
Passenger Class
Sex + Passenger Class
Correlation Analysis

A correlation heatmap is generated using relevant numerical variables such as:

survived
pclass
age
sibsp
parch
fare
📊 Data Visualization

The project contains multiple visualizations including:

Histograms
Box plots
Count plots
Scatter plots
Pair plots
Heatmaps

Each visualization is accompanied by an interpretation.

Standardization

Numerical variables such as:

Age
Fare

are standardized and checked to verify that their transformed distributions have approximately:

Mean = 0
Standard Deviation = 1
🤖 Machine Learning

The second notebook performs machine learning.

Notebook:

analytics/notebooks/02_modeling.ipynb
Data Preprocessing

The machine learning pipeline uses:

SimpleImputer
OneHotEncoder
StandardScaler
ColumnTransformer
Train-Test Split

A stratified train-test split is used to maintain the class distribution between training and testing datasets.

Classification Models

The following models are trained and compared:

Logistic Regression

A linear classification model used as a baseline.

Decision Tree

A tree-based classification model used to understand non-linear decision boundaries.

Random Forest

An ensemble of decision trees used to improve predictive performance and robustness.

📋 Model Evaluation

The models are evaluated using:

Confusion Matrix
Accuracy
Precision
Recall
F1 Score
ROC Curve
AUC Score

The results are compared in a single evaluation table.

⚖️ Class Imbalance

Different approaches are compared:

Baseline Random Forest
        │
        ├── class_weight="balanced"
        │
        └── SMOTE

SMOTE is used to create a more balanced training dataset and evaluate its effect on model performance.

🔧 Hyperparameter Tuning

Random Forest is optimized using:

GridSearchCV

The following parameters are tuned:

n_estimators
max_depth
max_features

The best parameter combination is reported.

📉 Regression Analysis

A Linear Regression model is also used to predict Fare.

The following metrics are calculated:

MAE
RMSE
R² Score
Adjusted R²

A residual plot is generated to analyze regression errors.

💾 Model Saving

The best machine learning pipeline is saved using Joblib:

analytics/models/best_random_forest_pipeline.joblib

The saved pipeline is then loaded again and tested on raw data to verify that it works correctly.

💡 Titanic Key Insights

The analysis provides several important insights:

Female passengers had a significantly higher survival rate than male passengers.
First-class passengers had a higher probability of survival.
Fare showed a positive relationship with survival.
Age contained missing values and was imputed using the median.
Deck contained a high percentage of missing values and was removed.
Random Forest provided strong overall classification performance.
SMOTE was used to address class imbalance.
Hyperparameter tuning was used to improve the Random Forest model.
▶️ Running the Titanic Project

Navigate to the analytics directory:

cd analytics

Install dependencies:

pip install -r requirements.txt

Launch Jupyter:

jupyter notebook

Run the notebooks in order:

01_eda.ipynb
02_modeling.ipynb
📚 Project 3 — Books Data Pipeline
Overview

The Books Data Pipeline is an end-to-end data engineering project that scrapes book information from the Books to Scrape website, cleans and transforms the collected data, stores it in a normalized SQLite database, performs SQL analysis, and exports the processed dataset to CSV.

Website:

https://books.toscrape.com/
🎯 Objectives

The pipeline performs the following operations:

Scrapes books from at least three categories
Handles pagination automatically
Extracts book information
Cleans scraped data
Converts prices from GBP to INR
Converts ratings into numeric values
Converts stock information into Boolean values
Stores data in SQLite
Uses normalized database tables
Executes SQL queries
Performs SQL JOIN operations
Reads SQL results into Pandas
Reproduces SQL JOIN operations using pd.merge()
Exports cleaned data to CSV

📂 Books Data Pipeline Structure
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
🌐 Data Source

The project collects information from:

Books to Scrape
https://books.toscrape.com/

The pipeline collects information such as:

Book Title
Price
Rating
Stock Availability
Category

The project produces more than 60 book records by scraping multiple categories.

🧹 Data Cleaning

The scraped data is cleaned and transformed before being stored.

The following operations are performed:

Currency symbols are removed.
GBP prices are converted into numeric values.
Ratings are converted from text into integers.
Stock availability is converted into Boolean values.
Invalid numerical values are handled safely.
Invalid rows are removed where necessary.
💷 Currency Conversion

The project uses a fixed conversion rate:

1 GBP = 105.50 INR

The following fields are generated:

price_gbp
price_inr
⭐ Rating Conversion

Text ratings are converted into numeric values:

Rating	Numeric
One	1
Two	2
Three	3
Four	4
Five	5
🗄️ SQLite Database

The processed data is stored in:

books_data.db

The database uses a normalized relational structure.

Categories Table
categories

Columns:

id
category_name
Books Table
books

Columns:

id
title
price_gbp
price_inr
rating
in_stock
category_id

The category_id column acts as a Foreign Key referencing the categories table.

🔍 SQL Analysis

The project demonstrates several SQL operations:

SELECT
WHERE
ORDER BY
LIMIT
DISTINCT
IN
BETWEEN
INNER JOIN

SQL results are:

Executed against SQLite.
Printed to the terminal.
Loaded into Pandas using pd.read_sql().

SQL JOIN results are also reproduced using:

pd.merge()
📄 CSV Output

The cleaned dataset is exported to:

books_data.csv

The output contains fields such as:

Title
Price
Rating
Stock
Category
price_gbp
price_inr
rating
in_stock
▶️ Running the Books Data Pipeline

Navigate to the project:

cd data_pipeline

Install dependencies:

pip install -r requirements.txt

Run the complete pipeline:

python main.py

Run SQL analysis:

python sql_queries.py
📊 Sample Books Data

Example records:

Title	Price	Rating	Category	Price INR
A Light in the Attic	£51.77	Three	Poetry	5461.74
Tipping the Velvet	£53.74	One	Historical Fiction	5669.57
Soumission	£50.10	One	Fiction	5285.55
🛠️ Technologies Used
Programming
Python
Data Engineering
Requests
BeautifulSoup4
Pandas
SQLite
Data Analytics
Pandas
NumPy
Matplotlib
Seaborn
Machine Learning
Scikit-learn
Imbalanced-learn
Joblib
AI / RAG
LangGraph
ChromaDB
Sentence Transformers
FastAPI
Streamlit
Development Tools
Jupyter Notebook
Git
GitHub
Docker
📦 Installation

Clone the repository:

git clone https://github.com/narramukesh/iit-patna-masai-projects.git

Navigate to the repository:

cd iit-patna-masai-projects

Create a virtual environment:

Windows
python -m venv .venv

Activate it:

.venv\Scripts\Activate.ps1

Install the main dependencies:

pip install -r requirements.txt

Each project also contains its own requirements.txt file if additional project-specific dependencies are required.

🚀 Quick Start
Project 1 — Zepto Support Assistant
cd support_assistant
pip install -r requirements.txt
python apps/embeddings.py
uvicorn apps.api:app --reload

In another terminal:

streamlit run apps/ui.py
Project 2 — Titanic Analytics
cd analytics
pip install -r requirements.txt
jupyter notebook

Then run:

01_eda.ipynb
02_modeling.ipynb
Project 3 — Books Data Pipeline
cd data_pipeline
pip install -r requirements.txt
python main.py
python sql_queries.py
🔐 Security

Sensitive information such as API keys, passwords, environment variables, and private credentials should not be committed to GitHub.

The repository uses .gitignore to prevent sensitive and generated files from being tracked.

Example:

.env
.venv/
__pycache__/
*.pyc

Generated databases and model artifacts should only be committed when they are intentionally required by the project.

📚 Skills Demonstrated

These projects demonstrate practical experience in:

Python
Python Programming
Modular Programming
Virtual Environments
Exception Handling
Web Scraping
Requests
BeautifulSoup
HTML Parsing
Pagination Handling
Data Engineering
ETL Pipelines
Data Cleaning
Data Transformation
SQLite
Database Design
Primary Keys
Foreign Keys
SQL
SELECT
WHERE
ORDER BY
LIMIT
DISTINCT
IN
BETWEEN
INNER JOIN
Data Analytics
Exploratory Data Analysis
Missing Value Analysis
Statistical Analysis
Correlation Analysis
Data Visualization
Feature Engineering
Machine Learning
Logistic Regression
Decision Trees
Random Forest
Linear Regression
Train-Test Split
Cross Validation
GridSearchCV
Model Evaluation
SMOTE
Feature Scaling
Machine Learning Pipelines
Artificial Intelligence
Retrieval-Augmented Generation
Embeddings
Vector Databases
Semantic Search
LangGraph
LLM Integration
Application Development
FastAPI
Streamlit
REST APIs
Pydantic
Docker
Developer Tools
Git
GitHub
Jupyter Notebook
VS Code
Virtual Environments
🎓 Learning Outcomes

Through these projects, I developed practical experience in the complete data and AI development lifecycle:

Data Collection
      ↓
Data Cleaning
      ↓
Data Transformation
      ↓
Data Storage
      ↓
Data Analysis
      ↓
Machine Learning
      ↓
Model Evaluation
      ↓
RAG / AI Applications
      ↓
API Development
      ↓
User Interface
      ↓
Deployment

These projects helped strengthen my understanding of how individual technologies can be combined to build complete, practical applications.

👨‍💻 Author
Narra Mukesh

Computer Science Engineering — Artificial Intelligence & Machine Learning

GitHub

https://github.com/narramukesh

🏆 IIT Patna × Masai

These projects were developed as part of the IIT Patna × Masai learning program and represent practical implementations of concepts in:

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
⭐ Repository Highlights

This repository demonstrates the ability to build projects ranging from traditional data pipelines to modern AI-powered applications:

📚 Books Data Pipeline
        │
        ├── Web Scraping
        ├── Data Cleaning
        ├── Pandas
        ├── SQLite
        └── SQL

📊 Titanic Analytics Pipeline
        │
        ├── EDA
        ├── Visualization
        ├── Machine Learning
        ├── SMOTE
        ├── Hyperparameter Tuning
        └── Model Deployment

🛒 Zepto Support Assistant
        │
        ├── RAG
        ├── Embeddings
        ├── ChromaDB
        ├── LangGraph
        ├── FastAPI
        ├── Streamlit
        └── Docker

📌 Final Note

This repository represents my hands-on learning and implementation across Data Engineering, Data Analytics, Machine Learning, and Generative AI.

Each project focuses on solving a practical problem while following a modular and maintainable project structure.

# 👨‍💻 Author

**Narra Mukesh**

Computer Science Engineering (AI & ML)

Hyderabad, Telangana, India

📧 Email: narramukesh007@gmail.com

🔗 GitHub: https://github.com/narramukesh