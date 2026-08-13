md


📚 Zepto Data Pipeline — Books Catalog Benchmark
A complete end-to-end data engineering pipeline that scrapes catalog-style product data from Books to Scrape, cleans and transforms the data, converts prices using the project's required fixed GBP-to-INR rate, loads the data into a normalized SQLite database, and performs SQL and Pandas analysis.

This module demonstrates the complete workflow:

Scrape → Clean → Transform → Convert → Store → Query → Analyze

Data Source
Books to Scrape

https://books.toscrape.com/

Books to Scrape is a public website created specifically for web-scraping practice. It requires no login, API key, or paid subscription.

The pipeline uses Python's requests and BeautifulSoup libraries to collect book catalog information.

Assignment Requirements Covered
This module satisfies the required data-pipeline tasks:

Scrape at least 60 books

Scrape books across at least 3 categories

Extract title, price, rating, availability, and category

Clean scraped fields into appropriate data types

Convert GBP prices to INR using the required fixed rate

Store data in a normalized SQLite database

Use a primary-key / foreign-key relationship

Execute SQL queries demonstrating the required SQL clauses

Demonstrate SELECT, WHERE, ORDER BY, LIMIT, DISTINCT, IN, and BETWEEN

Execute an SQL JOIN

Read SQL results using pd.read_sql()

Reproduce the JOIN using pd.merge()

Compare the SQL JOIN and Pandas JOIN results

Save SQL queries and their outputs

Provide a reproducible end-to-end pipeline

Dataset
The final scraped CSV dataset contains 1,000 book rows across 50 categories, exceeding the assignment minimum of:

60+ books

3+ categories

The scraper automatically discovers the available book categories and navigates through the paginated category pages without manual copy-pasting.

Each scraped book contains:

Column	Description
Title	Original book title
Price	Original price as displayed on the website
Rating	Original textual star rating
Stock	Original availability text
Category	Book category
price_gbp	Cleaned numeric GBP price
price_inr	Converted INR price
rating	Numeric rating from 1 to 5
in_stock	Boolean stock indicator
Web Scraping
The scraping process is implemented in:

data_pipeline/scraper.py

The scraper uses:

requests

BeautifulSoup

pandas

The scraper automatically discovers categories, visits category pages, follows pagination, extracts the required book fields, cleans the data, and saves the final dataset to books_data.csv.

HTTP requests use a timeout and explicit HTTP status-code checking. Request failures are handled so that an individual failed page does not silently produce invalid HTML.

Data Cleaning and Transformation
Price Cleaning
The original website provides prices in GBP, for example:

£51.77

The currency symbol is removed and the value is converted to a floating-point number.

The resulting column is price_gbp.

Example:

£51.77 → 51.77

Rating Conversion
The website provides ratings as text.

Website Rating	Numeric Rating
One	1
Two	2
Three	3
Four	4
Five	5
The resulting rating column contains integers from 1 to 5.

Availability Cleaning
The original availability text is converted into the Boolean column in_stock.

Books containing "In stock" are represented as True. Books without "In stock" are represented as False.

Handling Invalid Data
For prices, non-numeric values are converted to NaN using:

pd.to_numeric(errors="coerce")

Star ratings are converted using an explicit mapping from One through Five to integers from 1 through 5.

Rows with missing price_gbp or rating after parsing are removed using dropna() because these fields are required for downstream pricing and analysis.

This prevents malformed prices or ratings from entering the database while allowing valid records to continue through the pipeline.

GBP → INR Conversion
The assignment requires the following fixed project-defined conversion rate:

1 GBP = 105.50 INR

This is an artificial project baseline and is not a live exchange rate.

No currency API or external exchange-rate lookup is used.

The calculation is:

price_inr = price_gbp × 105.50

For example:

price_gbp = 51.77
price_inr = 51.77 × 105.50
= 5461.735
≈ 5461.74

Therefore:

price_gbp = 51.77
price_inr = 5461.74

SQLite Database
The SQLite database is stored in:

data_pipeline/books_data.db

The database uses a normalized two-table relational design.

categories
Column	Type	Constraint
id	INTEGER	PRIMARY KEY
category_name	TEXT	UNIQUE
books
Column	Type	Constraint
id	INTEGER	PRIMARY KEY
title	TEXT	
price_gbp	REAL	
price_inr	REAL	
rating	INTEGER	
in_stock	INTEGER	
category_id	INTEGER	FOREIGN KEY
The relationship is:

categories.id
│
│ 1-to-many
▼
books.category_id

The books.category_id column references categories.id.

Database Loading
Database creation and loading are implemented in:

data_pipeline/database.py

The pipeline:

Creates the SQLite database.

Creates the categories table.

Creates the books table.

Inserts unique categories.

Inserts cleaned book records.

Associates each book with its category using category_id.

SQL Analysis
SQL queries are implemented in:

data_pipeline/sql_queries.py

The project demonstrates:

SELECT

WHERE

ORDER BY

LIMIT

DISTINCT

IN

BETWEEN

JOIN

The project contains 7 SQL queries, which is more than the required minimum of 5.

SQL Query Coverage
Query	Requirement Demonstrated
Query 1	SELECT + WHERE
Query 2	ORDER BY
Query 3	LIMIT
Query 4	DISTINCT
Query 5	BETWEEN
Query 6	IN
Query 7	JOIN
SQL JOIN
The JOIN query combines the books and categories tables using their primary-key / foreign-key relationship.

The relationship is:

books.category_id
↓
categories.id

The JOIN returns title, category_name, rating, price_gbp, price_inr, and in_stock.

The query sorts the results by rating and price and returns the top 10 records.

SQL Query Output
The SQL queries and their outputs are saved in:

data_pipeline/sql_output.txt

Run:

python data_pipeline/sql_queries.py

The output file contains the query name, SQL query, query result, Pandas JOIN comparison, and equivalence result.

The current execution confirms that all SQL queries execute successfully and that the SQL JOIN and Pandas pd.merge() results are equivalent:

SQL queries executed successfully.
SQL JOIN and pandas pd.merge() equivalent: True

The generated output also contains:

Equivalent: True

SQL + Pandas Analysis
The project uses Pandas to read SQL results using:

pd.read_sql()

The SQL JOIN is independently reproduced using:

pd.merge()

The Pandas result is compared with the SQL JOIN result.

The current execution produces:

SQL JOIN and pandas pd.merge() equivalent: True

Therefore, the relational JOIN performed by SQLite is successfully reproduced using Pandas.

Project Structure
iit-patna-masai-projects/
│
├── data_pipeline/
│ ├── README.md
│ ├── requirements.txt
│ ├── main.py
│ ├── scraper.py
│ ├── database.py
│ ├── sql_queries.py
│ ├── books_data.csv
│ ├── books_data.db
│ └── sql_output.txt
│
└── ...

Technologies Used
Python

Requests

BeautifulSoup4

Pandas

SQLite3

SQL

Git

GitHub

Installation
From the repository root:

pip install -r data_pipeline/requirements.txt

Alternatively, from inside data_pipeline:

pip install -r requirements.txt

Main dependencies:

requests
beautifulsoup4
pandas

SQLite is provided through Python's standard library.

Run the Complete Pipeline
From the repository root:

python data_pipeline/main.py

This produces or updates:

data_pipeline/books_data.csv
data_pipeline/books_data.db

Run SQL Queries
From the repository root:

python data_pipeline/sql_queries.py

This executes all SQL queries and generates:

data_pipeline/sql_output.txt

Reproduce the Database
The SQLite database is included as:

data_pipeline/books_data.db

The database can also be recreated from the project scripts. The current generated database contains 999 book rows and 50 categories.

Overall workflow:

Books to Scrape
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
↓
pd.merge() verification

Example Cleaned Data
Title	price_gbp	price_inr	rating	in_stock	Category
A Light in the Attic	51.77	5461.74	3	True	Poetry
The conversion is:

51.77 × 105.50 = 5461.735

Rounded to two decimal places:

5461.74 INR

Validation Results
The generated CSV was validated using Pandas.

Current validation results:

CSV books: 1000
CSV categories: 50
Database books: 999
Database categories: 50

The rating values are:

1
2
3
4
5

The rating column is stored as an integer type.

The in_stock column contains Boolean values in the CSV. SQLite stores the Boolean values as INTEGER values (0/1), which is the normal SQLite representation of Boolean data.

The fixed conversion is based on:

1 GBP = 105.50 INR

The SQL query execution was validated successfully. The current SQL output contains no ERROR entries:

SQL queries executed successfully.

The SQL JOIN and Pandas pd.merge() results were validated as equivalent:

SQL JOIN and pandas pd.merge() equivalent: True

SQL Output Verification
The SQL output file can be checked for execution errors using PowerShell:

Select-String -Path data_pipeline/sql_output.txt -Pattern "ERROR:"

The JOIN equivalence can be checked using:

Select-String -Path data_pipeline/sql_output.txt -Pattern "Equivalent:"

Expected result:

Equivalent: True

Module Acceptance Checklist
Scraping using requests

HTML parsing using BeautifulSoup

At least 60 books

At least 3 categories

Title extraction

GBP price extraction

Star-rating extraction

Availability extraction

Category extraction

Numeric price_gbp

Integer rating

Boolean in_stock

Fixed conversion rate of 1 GBP = 105.50 INR

Numeric price_inr

Normalized SQLite database

Categories table

Books table

Primary-key / foreign-key relationship

SQL SELECT

SQL WHERE

SQL ORDER BY

SQL LIMIT

SQL DISTINCT

SQL IN

SQL BETWEEN

SQL JOIN

SQL results saved to sql_output.txt

Pandas pd.read_sql()

Pandas pd.merge()

SQL JOIN and Pandas JOIN verified as equivalent

Reproducible database generation

CSV contains 1,000 scraped rows across 50 categories

SQLite database contains 999 valid book rows across 50 categories

Design Decisions
Fixed Currency Rate
The required project-defined baseline is:

1 GBP = 105.50 INR

No external currency API is used because the fixed baseline is the required graded conversion.

Invalid Numeric Values
Invalid prices are converted using pd.to_numeric(errors="coerce").

Invalid ratings are handled through the explicit textual rating mapping.

Rows with invalid required numeric fields are removed using dropna().

Database Normalization
Categories are stored separately from books. The categories table contains unique category names, while books stores category_id as the foreign key.

SQL Analysis
Seven SQL queries demonstrate SELECT, WHERE, ORDER BY, LIMIT, DISTINCT, IN, BETWEEN, and JOIN.

The SQL statements and their outputs are saved in sql_output.txt.

SQL and Pandas Verification
The SQL JOIN is independently reproduced using Pandas pd.merge().

The SQL and Pandas results are compared directly.

The validation result is:

Equivalent: True

End-to-End Workflow
Scrape

Extract book fields

Clean prices

Convert ratings

Parse availability

Convert GBP → INR

Save CSV

Create normalized SQLite database

Insert categories

Insert books

Execute SQL queries

Save SQL outputs

Read data using pd.read_sql()

Reproduce JOIN using pd.merge()

Compare results

Author
Narra Mukesh

Computer Science Engineering — AI & ML

India

GitHub: https://github.com/narramukesh

