print("1. Main started")

from scraper import scrape_books
print("2. Scraper imported")

from database import create_database
print("3. Database imported")

df, categories = scrape_books()
print("4. Scraping completed")

create_database(categories, df)
print("5. Database completed")
