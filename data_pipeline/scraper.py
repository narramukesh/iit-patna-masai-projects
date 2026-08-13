from urllib import response

import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import logging

BASE_URL = "https://books.toscrape.com/"
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/138.0.0.0 Safari/537.36"
    )
}
books_data = []
def scrape_books():
    print("Scrape function started")
    response = requests.get(
    BASE_URL,
    headers=headers,
    timeout=10
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    categories = []
    sidebar = soup.find("aside")
    links = sidebar.find_all("a")

    for link in links[1:]:
        category_name = link.text.strip()
        category_url = f"{BASE_URL}{link['href']}"
        print(f"Found {len(categories)} categories")
        print("Starting category scraping...")
        
        categories.append({
            "Category Name": category_name,
            "Category URL": category_url
        })
        
    def scrape_category(category_url, category_name):
            books_data = []
            current_url = category_url
            while current_url:
                try:
                    response = requests.get(current_url, headers=headers, timeout=10)
                    logging.info(f"Status Code: {response.status_code}")
                    soup = BeautifulSoup(response.text, "html.parser") 
                except requests.exceptions.RequestException as e:
                    logging.error(f"Error occurred while fetching the page: {current_url}")
                    logging.error(f"Error: {e}")
                    break
                
                for book in soup.find_all("article", class_="product_pod"):
                    title = book.h3.a["title"]
                    price = book.find("p", class_="price_color").text
                    rating = book.find("p", class_="star-rating")["class"][1]
                    stock = book.find("p", class_="instock availability").text.strip()
                    
                    books_data.append({
                        "Title": title,
                        "Price": price,
                        "Rating": rating,
                        "Stock": stock,
                        "Category": category_name
                    }) 
                nxt_button = soup.find("li", class_="next")
                if nxt_button:
                    next_page_url = nxt_button.a["href"]
                    current_url = urljoin(current_url, next_page_url)
                else:
                    current_url = None
                
            return books_data

    all_books_data = []
    for category in categories:
        print("Scraping:", category["Category Name"])
        category_name = category["Category Name"]
        category_url = category["Category URL"]
        books_data = scrape_category(category_url, category_name)
        all_books_data.extend(books_data)
            
    df = pd.DataFrame(all_books_data)
    df["price_gbp"] = (
        df["Price"]
        .str.replace("Â£", "", regex=False)
        .str.replace("£", "", regex=False)
        .astype(float)
    )
    df["price_gbp"] = pd.to_numeric(
    df["price_gbp"],
    errors="coerce"
    )

    df["price_inr"] = (df["price_gbp"] * 105.50).round(2)

    df["rating"] = df["Rating"].map({
                                "One": 1,
                                "Two": 2,
                                "Three": 3,
                                "Four": 4,
                                "Five": 5
                            })
    df = df.dropna(
    subset=["price_gbp", "rating"]
    )
    df["in_stock"] = df["Stock"].str.contains("In stock").map({True: True,
                                                                False: False})

    logging.info("Finished scraping books data.")
    logging.info(df.head())
    df = df.dropna(how="all")
    df.to_csv("books_data.csv", index=False)
    logging.info("CSV File Books data saved to books_data.csv")
    print("Scraping finished")
    return df, categories



