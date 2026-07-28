from pathlib import Path
import sqlite3
import pandas as pd

DB_PATH = Path(__file__).parent / "books_data.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("\nQuery 1: Books with rating 5\n")

query1 = """
SELECT title, rating
FROM books
WHERE rating = 5;
"""

cursor.execute(query1)

for row in cursor.fetchall():
    print(row)
    
    print("\nQuery 2: Top 10 Most Expensive Books\n")

query2 = """
SELECT title, price_inr
FROM books
ORDER BY price_inr DESC
LIMIT 10;
"""

cursor.execute(query2)

for row in cursor.fetchall():
    print(row)
    
    print("\nQuery 3: Distinct Ratings\n")

query3 = """
SELECT DISTINCT rating
FROM books;
"""

cursor.execute(query3)

for row in cursor.fetchall():
    print(row)
    
    print("\nQuery 4: Books with Rating 4 or 5\n")

query4 = """
SELECT title, rating
FROM books
WHERE rating IN (4,5);
"""

cursor.execute(query4)

for row in cursor.fetchall():
    print(row)
    
    print("\nQuery 5: Books with Categories\n")

query5 = """
SELECT
    b.title,
    c.category_name
FROM books b
JOIN categories c
ON b.category_id = c.id
LIMIT 20;
"""

cursor.execute(query5)

for row in cursor.fetchall():
    print(row)
    
    print("\nQuery 6: Books Between ₹3000 and ₹5000\n")

query6 = """
SELECT title, price_inr
FROM books
WHERE price_inr BETWEEN 3000 AND 5000;
"""

cursor.execute(query6)

for row in cursor.fetchall():
    print(row)
    
    print("\nReading Query 2 using pd.read_sql()\n")

df_query2 = pd.read_sql(query2, conn)
print(df_query2)

print("\nReading Query 5 using pd.read_sql()\n")

df_query5 = pd.read_sql(query5, conn)
print(df_query5)

books_df = pd.read_sql("SELECT * FROM books", conn)
categories_df = pd.read_sql("SELECT * FROM categories", conn)

merged_df = pd.merge(
    books_df,
    categories_df,
    left_on="category_id",
    right_on="id",
)

print("\nJOIN using pd.merge()\n")

print(
    merged_df[
        ["title", "category_name"]
    ].head(20)
)

print("\nSQL JOIN Output\n")
print(df_query5.head(20))

print("\nPandas Merge Output\n")
print(
    merged_df[
        ["title", "category_name"]
    ].head(20)
)
    
conn.close()