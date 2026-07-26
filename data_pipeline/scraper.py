import requests
import pandas as pd
from bs4 import BeautifulSoup
BASE_URL = "https://books.toscrape.com/"
books_data = []
response = requests.get(BASE_URL, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")
categories = []
sidebar = soup.find("aside")
links = sidebar.find_all("a")

for link in links[1:]:
    category_name = link.text.strip()
    category_url = f"{BASE_URL}{link['href']}"
    
    categories.append({
        "Category Name": category_name,
        "Category URL": category_url
    })
    
def scrape_books(category_url, category_name):
        response = requests.get(category_url, timeout=10)
        print("response status code:", response.status_code)
        soup = BeautifulSoup(response.text, "html.parser")
        books_data = []
        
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
            
        return books_data

all_books_data = []
for category in categories:
    category_name = category["Category Name"]
    category_url = category["Category URL"]
    books_data = scrape_books(category_url, category_name)
    all_books_data.extend(books_data)
        
df = pd.DataFrame(all_books_data)
df["price_gbp"] = (
    df["Price"]
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

df["price_gbp"] = df["price_gbp"] * 105.50
df["price_inr"] = df["price_gbp"].round(2)

df["rating"] = df["Rating"].map({
                            "One": 1,
                            "Two": 2,
                            "Three": 3,
                            "Four": 4,
                            "Five": 5
                        })
df["in_stock"] = df["Stock"].str.contains("In stock").map({True: True,
                                                            False: False})

print("Finished scraping books data.")
print(df.head())
df.to_csv("books_data.csv", index=False)
print("Books data saved to books_data.csv")


