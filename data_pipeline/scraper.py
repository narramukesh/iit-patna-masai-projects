import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://books.toscrape.com"

response = requests.get(url)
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
        "Stock": stock
    })
    
df = pd.DataFrame(books_data)

df["price_gbp"] = df["Price"].str.replace("Â£", "", regex=False).astype(float)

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

print(df)