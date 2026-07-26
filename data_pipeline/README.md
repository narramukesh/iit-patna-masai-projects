# 📚 Books Data Pipeline

A Python-based web scraping project that extracts book information from the **Books to Scrape** website, cleans the data using **Pandas**, and exports the processed dataset to a CSV file.

---

## 🌐 Website

https://books.toscrape.com/

---

# 🚀 Project Overview

This project demonstrates a simple data pipeline using Python.

The pipeline performs the following tasks:

- Downloads webpages using Requests
- Parses HTML using BeautifulSoup
- Extracts book information from all available categories
- Cleans and transforms the collected data using Pandas
- Exports the cleaned dataset as a CSV file

---

# ✨ Features

- Scrapes all available book categories
- Extracts:
  - Book Title
  - Price (GBP)
  - Rating
  - Stock Availability
  - Category
- Cleans and transforms the extracted data
- Exports the final dataset to CSV

---

# 📊 Dataset Information

Current dataset contains:

- ✅ 518 Books
- ✅ 50 Categories

Each record contains:

- Title
- Price
- Rating
- Stock
- Category

---

# 🧹 Data Cleaning

The following preprocessing steps are performed:

- Removed the currency symbol from prices
- Converted prices from string to float (`price_gbp`)
- Converted GBP prices to INR (`price_inr`)
- Converted text ratings into numeric values
- Converted stock availability into Boolean values

### Rating Conversion

| Rating | Numeric |
|--------|---------|
| One    | 1       |
| Two    | 2       |
| Three  | 3       |
| Four   | 4       |
| Five   | 5       |

---

# 📁 Project Structure

```
MASAI PROJECT/
│
├── README.md
├── .gitignore
│
└── data_pipeline/
    ├── scraper.py
    ├── books_data.csv
    └── requirements.txt
```

---

# 🛠 Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas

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
python data_pipeline/scraper.py
```

---

# 📄 Output

Running the project generates:

```
books_data.csv
```

The CSV file contains:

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

- Web Scraping
- HTML Parsing
- Requests Library
- BeautifulSoup
- Pandas
- Data Cleaning
- Data Transformation
- Python Functions
- Lists & Dictionaries
- CSV File Generation
- Git
- GitHub

---

# 👨‍💻 Author

**Narra Mukesh**

Computer Science Engineering (AI & ML)

Hyderabad, Telangana, India

📧 Email: narramukesh007@gmail.com

🔗 GitHub: https://github.com/narramukesh