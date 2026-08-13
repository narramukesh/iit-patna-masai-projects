import sqlite3
import pandas as pd


DB_PATH = "books_data.db"
OUTPUT_PATH = "sql_output.txt"


queries = {
    "Query 1 - SELECT and WHERE": """
        SELECT title, price_gbp, rating, in_stock
        FROM books
        WHERE in_stock = 1;
    """,

    "Query 2 - ORDER BY": """
        SELECT title, price_gbp
        FROM books
        ORDER BY price_gbp DESC;
    """,

    "Query 3 - LIMIT": """
        SELECT title, price_gbp, rating
        FROM books
        ORDER BY rating DESC
        LIMIT 10;
    """,

    "Query 4 - DISTINCT": """
        SELECT DISTINCT category_name
        FROM categories
        ORDER BY category_name;
    """,

    "Query 5 - BETWEEN": """
        SELECT title, price_gbp, price_inr
        FROM books
        WHERE price_gbp BETWEEN 10 AND 30
        ORDER BY price_gbp;
    """,

    "Query 6 - IN": """
        SELECT title, rating, in_stock
        FROM books
        WHERE rating IN (4, 5)
        ORDER BY rating DESC;
    """,

    "Query 7 - JOIN": """
        SELECT
            b.title,
            c.category_name,
            b.rating,
            b.price_gbp,
            b.price_inr,
            b.in_stock
        FROM books b
        JOIN categories c
            ON b.category_id = c.category_id
        ORDER BY b.rating DESC, b.price_gbp DESC
        LIMIT 10;
    """
}


def main():

    conn = sqlite3.connect(DB_PATH)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as output:

        output.write("ZEPT0 DATA PIPELINE - SQL QUERY OUTPUT\n")
        output.write("=" * 80 + "\n\n")

        for query_name, query in queries.items():

            output.write("=" * 80 + "\n")
            output.write(f"{query_name}\n")
            output.write("=" * 80 + "\n")

            output.write("\nSQL QUERY:\n")
            output.write(query.strip())
            output.write("\n\n")

            try:
                df = pd.read_sql_query(query, conn)

                output.write("OUTPUT:\n")
                output.write(df.to_string(index=False))
                output.write("\n\n")

            except Exception as e:
                output.write(f"ERROR: {e}\n\n")

    conn.close()

    print(f"SQL queries executed successfully.")
    print(f"Output saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()