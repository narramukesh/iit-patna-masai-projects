# 📚 Books Data Pipeline

A Python-based Data Pipeline project that scrapes book information from the **Books to Scrape** website, cleans the data using **Pandas**, stores the processed data in a **SQLite database**, and exports the dataset to a CSV file.

---

# 🌐 Website

https://books.toscrape.com/

---

# 🚀 Project Overview

This project demonstrates an end-to-end Data Pipeline built using Python.

The pipeline performs the following tasks:

- Scrapes book information from all categories
- Handles pagination automatically
- Cleans and transforms the collected data
- Stores the cleaned data into a SQLite database
- Exports the cleaned dataset to a CSV file

---

# ✨ Features

- Scrapes books from at least 3 categories
- Handles pagination automatically
- Collects 60+ book records
- Extracts:
  - Book Title
  - Price
  - Rating
  - Stock Availability
  - Category
- Cleans and transforms the data
- Stores data in SQLite
- Exports data to CSV

---

# 📊 Dataset Information

The pipeline scrapes book information from **at least 3 categories**, resulting in a dataset containing **60 or more books**, satisfying the assignment requirements.

Each record contains:

- Title
- Price
- Rating
- Stock Availability
- Category
- Price (GBP)
- Price (INR)

---

## Data Cleaning Decisions

- Currency symbols were removed before numeric conversion.
- Prices were converted to numeric values.
- Ratings were converted from text to integers.
- Stock availability was converted to Boolean values.
- If a row contained invalid or unparseable numeric values, it was removed from the dataset using `dropna()` to ensure the pipeline continued without crashing.

### Rating Conversion

| Rating | Numeric |
|---------|---------|
| One | 1 |
| Two | 2 |
| Three | 3 |
| Four | 4 |
| Five | 5 |

---

# 🗄 Database

SQLite database: **books_data.db**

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

The **category_id** is linked to the **categories** table using a Foreign Key.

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

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/narramukesh/Books-Data-Pipeline.git
```

Move into the project directory

```bash
cd Books-Data-Pipeline
```

Install dependencies

```bash
pip install -r data_pipeline/requirements.txt
```

---

# ▶️ Run the Project

```bash
python data_pipeline/main.py
```

---

# 📄 Output

Running the project generates:

- books_data.csv
- books_data.db

The SQLite database contains:

- categories table
- books table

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
- SQL
- Database Design
- Foreign Keys
- CSV Generation
- Modular Python Programming
- Git
- GitHub

---

Last updated: July 2026
Project completed for Data Pipeline Assignment.

# 👨‍💻 Author

Narra Mukesh


Hyderabad, Telangana, India

📧 Email: narramukesh007@gmail.com

🔗 GitHub: https://github.com/narramukesh