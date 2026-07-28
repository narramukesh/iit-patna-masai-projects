from pathlib import Path
import sqlite3

def create_database(categories, df):
    DB_PATH = Path(__file__).parent / "books_data.db"

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT UNIQUE
    )
    """)

    cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    price_gbp REAL,
    price_inr REAL,
    rating INTEGER,
    in_stock BOOLEAN,
    category_id INTEGER,
    FOREIGN KEY(category_id) REFERENCES categories(id),
    UNIQUE(title, category_id)
)
""")
    print("inserting data into categories and books tables")
    for category in categories:
        category_name = category["Category Name"]

        cursor.execute("""
        INSERT OR IGNORE INTO categories (category_name)
        VALUES (?)
        """, (category_name,))
        
    print("inserting data into books table")    
    for _, book in df.iterrows():
        cursor.execute("""
        SELECT id
        FROM categories
        WHERE category_name = ?
        """, (book["Category"],))
        result = cursor.fetchone()

        if result:
            category_id = result[0]
        else:
            continue

        cursor.execute("""
            INSERT OR IGNORE INTO books (            
            title,
            price_gbp,
            price_inr,
            rating,
            in_stock,
            category_id
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            book["Title"],
            book["price_gbp"],
            book["price_inr"],
            book["rating"],
            book["in_stock"],
            category_id
        ))
            

    conn.commit()
    conn.close()

    print("Categories and Books tables are ready!")

