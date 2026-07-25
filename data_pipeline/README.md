# Data Pipeline - Web Scraping Project

## Project Description

This project is developed using Python to scrape book information from the public website:

https://books.toscrape.com

The extracted data is cleaned using pandas and prepared for further processing.



## Features Implemented

The following details are scraped for each book:

- Title
- Price (GBP)
- Rating
- Stock Availability

The scraped data is stored in a pandas DataFrame.



## Data Cleaning

The following cleaning operations are performed:

- Converted price from string to float (`price_gbp`)
- Converted price from GBP to INR using the fixed conversion rate:

```
1 GBP = 105.50 INR
```

- Converted text ratings into integer values.

| Text Rating | Integer Rating |
|-------------|----------------|
| One         | 1              |
| Two         | 2              |
| Three       | 3              |
| Four        | 4              |
| Five        | 5              |

- Converted stock availability into Boolean values (`True` / `False`).



## Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas



## Project Structure

```
MASAI PROJECT/
│
├── .venv/
├── .gitignore
│
└── data_pipeline/
    ├── scraper.py
    ├── requirements.txt
    └── README.md
```



## Installations

Install the required libraries:

```bash
pip install -r requirements.txt
```



## To Run the Project Use This Command 

```bash
python scraper.py
```