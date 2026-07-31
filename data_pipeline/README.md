# 📚 Books Data Pipeline

A Python-based Data Pipeline project that scrapes book information from the **Books to Scrape** website, cleans and transforms the collected data using **Pandas**, stores the processed data in a **SQLite** database, executes SQL queries for analysis, and exports the cleaned dataset to a CSV file.

---

# 🌐 Website

https://books.toscrape.com/

---

# 🚀 Project Overview

This project demonstrates an end-to-end Data Pipeline built using Python.

The pipeline performs the following tasks:

- Scrapes book information from at least **3 categories**
- Handles pagination automatically
- Cleans and transforms the collected data
- Converts prices from GBP to INR
- Stores the cleaned data in a normalized SQLite database
- Executes SQL queries for data analysis
- Reads SQL query results into Pandas DataFrames
- Reproduces SQL JOIN operations using `pd.merge()`
- Exports the cleaned dataset to a CSV file

---

# ✨ Features

- Scrapes books from **3 or more categories**
- Collects **60+ book records**
- Handles pagination automatically
- Extracts:
  - Book Title
  - Price (GBP)
  - Star Rating
  - Stock Availability
  - Category
- Cleans and transforms the scraped data
- Converts prices to INR
- Stores data in SQLite
- Executes SQL queries
- Reads SQL results into Pandas
- Demonstrates JOIN operations using both SQL and Pandas
- Exports cleaned data to CSV

---

# 📊 Dataset Information

The pipeline scrapes book information from **at least 3 categories**, producing a dataset containing **60 or more books**, satisfying the assignment requirements.

Each record contains:

- Title
- Price
- Rating
- Stock Availability
- Category
- price_gbp
- price_inr
- rating
- in_stock

---

# 🧹 Data Cleaning Decisions

The following preprocessing steps are performed:

- Removed currency symbols from prices.
- Converted prices into numeric values (`price_gbp`).
- Converted text ratings into integer values (1–5).
- Converted stock availability into Boolean values.
- Converted GBP prices into INR using the fixed conversion rate:

  **1 GBP = 105.50 INR**

- Invalid or unparseable numeric values are handled safely using `pd.to_numeric(errors="coerce")`.
- Rows containing invalid numeric values are removed using `dropna()` to prevent pipeline failures.

---

## ⭐ Rating Conversion

| Rating | Numeric |
|---------|---------|
| One | 1 |
| Two | 2 |
| Three | 3 |
| Four | 4 |
| Five | 5 |

---

# 🗄 Database

SQLite database:

**books_data.db**

The project uses a normalized relational database with a Primary Key / Foreign Key relationship.

## Tables

### categories

| Column |
|----------|
| id |
| category_name |

### books

| Column |
|----------|
| id |
| title |
| price_gbp |
| price_inr |
| rating |
| in_stock |
| category_id |

`category_id` is a Foreign Key referencing the `categories` table.

---

# 🔍 SQL Operations

The project demonstrates the following SQL operations:

- SELECT
- WHERE
- ORDER BY
- LIMIT
- DISTINCT
- IN
- BETWEEN
- INNER JOIN

SQL query results are:

- Executed against the SQLite database
- Printed to the console
- Read into Pandas using `pd.read_sql()`

The SQL JOIN result is also reproduced using **`pd.merge()`** to demonstrate equivalent functionality in Pandas.

---

# 📁 Project Structure

```text
Books-Data-Pipeline/
│
├── README.md
├── .gitignore
│
└── data_pipeline/
    ├── main.py
    ├── scraper.py
    ├── database.py
    ├── sql_queries.py
    ├── books_data.csv
    ├── books_data.db
    └── requirements.txt
```

---

# 🛠 Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas
- SQLite3
- SQL
- Git
- GitHub

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/narramukesh/Books-Data-Pipeline.git
```

Move into the project directory:

```bash
cd Books-Data-Pipeline
```

Install the required dependencies:

```bash
pip install -r data_pipeline/requirements.txt
```

---

# ▶️ Run the Project

Execute the pipeline:

```bash
python data_pipeline/main.py
```

Execute SQL queries:

```bash
python data_pipeline/sql_queries.py
```

---

# 📄 Output

Running the pipeline generates:

- `books_data.csv`
- `books_data.db`

The SQLite database contains:

- `categories`
- `books`

The CSV contains the following columns:

| Column |
|----------|
| Title |
| Price |
| Rating |
| Stock |
| Category |
| price_gbp |
| price_inr |
| rating |
| in_stock |

The SQL query results are printed to the terminal and demonstrated using both SQL and Pandas.

---

# 📋 Sample Output

| Title | Price | Rating | Category | price_inr |
|-------|-------|--------|----------|-----------:|
| A Light in the Attic | £51.77 | Three | Poetry | 5461.74 |
| Tipping the Velvet | £53.74 | One | Historical Fiction | 5669.57 |
| Soumission | £50.10 | One | Fiction | 5285.55 |

---

# 💡 Skills Demonstrated

- Python Programming
- Web Scraping
- Requests
- BeautifulSoup
- HTML Parsing
- Pagination Handling
- Pandas
- Data Cleaning
- Data Transformation
- SQLite Database
- Database Design
- Primary Keys
- Foreign Keys
- SQL Queries
- SQL JOIN
- Pandas `read_sql()`
- Pandas `merge()`
- CSV Generation
- Modular Python Programming
- Git
- GitHub

---

# 📌 Notes

- Fixed Currency Conversion Rate: **1 GBP = 105.50 INR**
- Developed as part of the **Data Pipeline Assignment**
- The project follows a modular architecture consisting of separate scraping, database, and SQL query modules.

---

# 👨‍💻 Author

**Narra Mukesh**

Computer Science Engineering (AI & ML)

Hyderabad, Telangana, India

📧 Email: narramukesh007@gmail.com

🔗 GitHub: https://github.com/narramukesh