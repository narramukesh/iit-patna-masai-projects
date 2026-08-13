# 📚 Zepto Data Pipeline — Books Catalog Benchmark

A complete end-to-end data engineering pipeline that scrapes catalog-style product data from **Books to Scrape**, cleans and transforms the data, converts prices using the project's required fixed GBP-to-INR rate, loads the data into a normalized SQLite database, and performs SQL and Pandas analysis.

This module demonstrates the complete workflow:

**Scrape → Clean → Transform → Convert → Store → Query → Analyze**

---

## 🌐 Data Source

**Books to Scrape**

https://books.toscrape.com/

Books to Scrape is a public website created specifically for web-scraping practice. It requires no login, API key, or paid subscription.

The pipeline uses Python's `requests` and `BeautifulSoup` libraries to collect book catalog information.

---

# 🎯 Assignment Requirements Covered

This module satisfies the following requirements:

* Scrape at least 60 books
* Scrape books across at least 3 categories
* Extract title, price, rating, availability, and category
* Clean scraped fields into appropriate data types
* Convert GBP prices to INR using the required fixed rate
* Store data in a normalized SQLite database
* Use a primary-key / foreign-key relationship
* Execute multiple SQL queries
* Demonstrate `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `DISTINCT`, `IN`, and `BETWEEN`
* Execute an SQL `JOIN`
* Read SQL results using `pd.read_sql()`
* Reproduce the JOIN using `pd.merge()`
* Save SQL queries and their outputs
* Provide a reproducible end-to-end pipeline

---

# 📊 Dataset

The scraper collects book information from multiple categories and paginated category pages.

The final dataset contains **1,000 books across 50 categories**, which exceeds the minimum requirement of:

* **60+ books**
* **3+ categories**

Each scraped book contains the following information:

| Column      | Description                       |
| ----------- | --------------------------------- |
| `Title`     | Original book title               |
| `Price`     | Price as displayed on the website |
| `Rating`    | Original textual star rating      |
| `Stock`     | Original availability text        |
| `Category`  | Book category                     |
| `price_gbp` | Cleaned numeric GBP price         |
| `price_inr` | Converted INR price               |
| `rating`    | Numeric rating from 1 to 5        |
| `in_stock`  | Boolean stock indicator           |

---

# 🕷️ Web Scraping

The scraping process is implemented in:

```text
data_pipeline/scraper.py
```

The scraper uses:

* `requests`
* `BeautifulSoup`
* `pandas`

The scraper automatically navigates through the required category pages and extracts the required fields from each book.

HTTP requests use a timeout and explicit HTTP status-code checking so that failed requests do not silently produce invalid HTML.

---

# 🧹 Data Cleaning and Transformation

The scraped data contains prices and ratings in human-readable text format. These fields are cleaned before being stored.

## Price Cleaning

The original website provides prices in GBP, for example:

```text
£51.77
```

The currency symbol is removed and the value is converted to a floating-point number.

The resulting column is:

```text
price_gbp
```

For example:

```text
£51.77 → 51.77
```

---

## ⭐ Rating Conversion

The website provides ratings as text.

The following mapping is used:

| Website Rating | Numeric Rating |
| -------------- | -------------: |
| One            |              1 |
| Two            |              2 |
| Three          |              3 |
| Four           |              4 |
| Five           |              5 |

The resulting column is:

```text
rating
```

with values from **1 to 5**.

---

## 📦 Availability Cleaning

The original availability text is converted into a Boolean column:

```text
in_stock
```

Books listed as available/in stock are represented as:

```text
True
```

Books that are not available are represented as:

```text
False
```

---

# 💱 GBP → INR Conversion

The assignment requires a fixed project-defined conversion rate.

The pipeline uses:

> **1 GBP = 105.50 INR**

This is an artificial project baseline and is **not a live exchange rate**.

No currency API or external exchange-rate lookup is used.

The calculation is:

```text
price_inr = price_gbp × 105.50
```

For example:

```text
price_gbp = 51.77

price_inr = 51.77 × 105.50
          = 5461.735
          ≈ 5461.74
```

Therefore:

```text
price_gbp = 51.77
price_inr = 5461.74
```

The original GBP value remains unchanged in `price_gbp`.

---

# 🧯 Handling Invalid Data

The pipeline is designed not to crash if a scraped value cannot be converted.

Numeric fields are converted using:

```python
pd.to_numeric(errors="coerce")
```

If a required numeric field cannot be parsed, it becomes `NaN`.

Rows containing invalid required numeric values are removed using `dropna()`.

This approach was chosen because the scraped dataset is large enough to safely remove malformed rows while ensuring that invalid values are not silently converted into incorrect prices or ratings.

No invalid values are intentionally left in the final cleaned dataset.

---

# 🗄️ SQLite Database

The cleaned dataset is stored in:

```text
books_data.db
```

The database uses a normalized two-table relational design.

## Database Schema

### `categories`

| Column          | Type    | Constraint  |
| --------------- | ------- | ----------- |
| `id`            | INTEGER | PRIMARY KEY |
| `category_name` | TEXT    | UNIQUE      |

---

### `books`

| Column        | Type    | Constraint  |
| ------------- | ------- | ----------- |
| `id`          | INTEGER | PRIMARY KEY |
| `title`       | TEXT    |             |
| `price_gbp`   | REAL    |             |
| `price_inr`   | REAL    |             |
| `rating`      | INTEGER |             |
| `in_stock`    | INTEGER |             |
| `category_id` | INTEGER | FOREIGN KEY |

The relationship is:

```text
categories.id
      │
      │ 1-to-many
      ▼
books.category_id
```

This avoids storing the same category name repeatedly for every book and satisfies the normalized relational database requirement.

---

# 🧱 Database Loading

Database creation and loading are implemented in:

```text
data_pipeline/database.py
```

The pipeline:

1. Creates the SQLite database.
2. Creates the `categories` table.
3. Creates the `books` table.
4. Inserts unique categories.
5. Inserts cleaned book records.
6. Connects every book to its category using the foreign key.

The database can therefore be regenerated from the scraping/cleaning pipeline rather than depending only on the committed `.db` file.

---

# 🔎 SQL Analysis

SQL queries are implemented in:

```text
data_pipeline/sql_queries.py
```

The project demonstrates the following SQL operations:

* `SELECT`
* `WHERE`
* `ORDER BY`
* `LIMIT`
* `DISTINCT`
* `IN`
* `BETWEEN`
* `JOIN`

The project uses more than the required minimum of five SQL queries.

---

## SQL Query Coverage

| Query   | SQL Requirement    |
| ------- | ------------------ |
| Query 1 | `SELECT` + `WHERE` |
| Query 2 | `ORDER BY`         |
| Query 3 | `LIMIT`            |
| Query 4 | `DISTINCT`         |
| Query 5 | `BETWEEN`          |
| Query 6 | `IN`               |
| Query 7 | `JOIN`             |

The JOIN combines:

```text
books
```

with:

```text
categories
```

using their primary-key / foreign-key relationship.

---

# 📄 SQL Query Output

The SQL queries are executed using:

```text
data_pipeline/sql_queries.py
```

Both the SQL statements and their execution results are saved to:

```text
data_pipeline/sql_output.txt
```

Run:

```bash
python data_pipeline/sql_queries.py
```

The generated output file contains:

* Query name
* SQL query
* Query result
* Any execution error, if encountered

This provides a reproducible record of the SQL analysis rather than relying only on terminal output.

---

# 🐼 SQL + Pandas Analysis

The pipeline also demonstrates how SQL results can be loaded into Pandas using:

```python
pd.read_sql()
```

At least two SQL query results are read back into Pandas DataFrames.

The JOIN result is independently reproduced using:

```python
pd.merge()
```

on the in-memory DataFrames.

The two approaches demonstrate equivalent relational operations:

```text
SQL JOIN
   ↓
SQLite result
   ↓
pd.read_sql()
```

and:

```text
Pandas DataFrames
   ↓
pd.merge()
   ↓
Equivalent JOIN result
```

This confirms that the database relationship can be reproduced using Pandas operations without executing the JOIN in SQL.

---

# 📁 Project Structure

```text
iit-patna-masai-projects/
│
├── data_pipeline/
│   │
│   ├── README.md
│   ├── requirements.txt
│   │
│   ├── main.py
│   ├── scraper.py
│   ├── database.py
│   ├── sql_queries.py
│   │
│   ├── books_data.csv
│   ├── books_data.db
│   └── sql_output.txt
│
└── ...
```

---

# 🛠️ Technologies Used

* Python
* Requests
* BeautifulSoup4
* Pandas
* SQLite3
* SQL
* Git
* GitHub

---

# 📦 Installation

From the root project directory:

```bash
pip install -r data_pipeline/requirements.txt
```

Or from inside the `data_pipeline` directory:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Complete Pipeline

From the repository root:

```bash
python data_pipeline/main.py
```

This runs the data pipeline and produces/updates:

```text
data_pipeline/books_data.csv
data_pipeline/books_data.db
```

---

# 🔍 Run SQL Queries

From the repository root:

```bash
python data_pipeline/sql_queries.py
```

This executes all required SQL queries and generates:

```text
data_pipeline/sql_output.txt
```

---

# 🔄 Reproduce the Database

The SQLite database is included as:

```text
data_pipeline/books_data.db
```

The database can also be recreated from the project scripts.

The general workflow is:

```text
Website
   ↓
scraper.py
   ↓
Raw scraped data
   ↓
Cleaning + type conversion
   ↓
GBP → INR conversion
   ↓
database.py
   ↓
SQLite
   ├── categories
   └── books
          ↓
     sql_queries.py
          ↓
     SQL analysis
          ↓
     Pandas analysis
```

---

# 📋 Example Output

Example cleaned record:

| Title                | price_gbp | price_inr | rating | in_stock | Category |
| -------------------- | --------: | --------: | -----: | -------- | -------- |
| A Light in the Attic |     51.77 |   5461.74 |      3 | True     | Poetry   |

The important conversion is:

```text
51.77 GBP × 105.50 = 5461.735 INR
```

which is stored as:

```text
5461.74 INR
```

---

# ✅ Module Acceptance Checklist

The following requirements are implemented in this module:

* [x] Scraping using `requests`
* [x] HTML parsing using `BeautifulSoup`
* [x] At least 60 books
* [x] At least 3 categories
* [x] Title extraction
* [x] GBP price extraction
* [x] Star-rating extraction
* [x] Availability extraction
* [x] Category extraction
* [x] Numeric `price_gbp`
* [x] Integer `rating`
* [x] Boolean `in_stock`
* [x] Fixed conversion rate of **1 GBP = 105.50 INR**
* [x] Numeric `price_inr`
* [x] Normalized SQLite database
* [x] Categories table
* [x] Books table
* [x] Primary-key / foreign-key relationship
* [x] SQL `SELECT`
* [x] SQL `WHERE`
* [x] SQL `ORDER BY`
* [x] SQL `LIMIT`
* [x] SQL `DISTINCT`
* [x] SQL `IN`
* [x] SQL `BETWEEN`
* [x] SQL `JOIN`
* [x] SQL results saved to `sql_output.txt`
* [x] Pandas `pd.read_sql()`
* [x] Pandas `pd.merge()`
* [x] Reproducible database generation

---

# 📝 Design Decisions

### Fixed currency rate

The required project-defined baseline is used:

```text
1 GBP = 105.50 INR
```

No external currency API is required.

### Invalid numeric values

Invalid numeric values are converted to `NaN` using `errors="coerce"` and rows with invalid required numeric fields are removed.

This prevents malformed scraped records from entering the database.

### Database normalization

Categories are stored separately from books so that category names are not repeatedly stored for every book. The `books.category_id` foreign key establishes the relationship.

### SQL and Pandas verification

SQL JOIN results are compared with an equivalent Pandas `merge()` operation to demonstrate that the relational result can be reproduced in memory.

---

# 👨‍💻 Author

**Narra Mukesh**

Computer Science Engineering — AI & ML

India

GitHub: https://github.com/narramukesh
