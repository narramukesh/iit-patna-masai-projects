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
            ON b.category_id = c.id
        ORDER BY b.rating DESC, b.price_gbp DESC
        LIMIT 10;
    """
}

def main():
    conn = sqlite3.connect(DB_PATH)

    books_df = pd.read_sql(
        "SELECT * FROM books",
        conn
    )

    categories_df = pd.read_sql(
        "SELECT * FROM categories",
        conn
    )

    pandas_join = pd.merge(
        books_df,
        categories_df,
        left_on="category_id",
        right_on="id",
        how="inner"
    )

    pandas_join = pandas_join[
        [
            "title",
            "category_name",
            "rating",
            "price_gbp",
            "price_inr",
            "in_stock"
        ]
    ]

    pandas_join = pandas_join.sort_values(
        ["rating", "price_gbp"],
        ascending=[False, False]
    ).head(10).reset_index(drop=True)

    sql_join_result = None

    with open(OUTPUT_PATH, "w", encoding="utf-8") as output:
        output.write("ZEPTO DATA PIPELINE - SQL QUERY OUTPUT\n")
        output.write("=" * 80 + "\n\n")

        for query_name, query in queries.items():
            output.write("=" * 80 + "\n")
            output.write(f"{query_name}\n")
            output.write("=" * 80 + "\n")
            output.write("\nSQL QUERY:\n")
            output.write(query.strip())
            output.write("\n\n")

            try:
                df = pd.read_sql(query, conn)

                output.write("OUTPUT:\n")
                output.write(df.to_string(index=False))
                output.write("\n\n")

                if query_name == "Query 7 - JOIN":
                    sql_join_result = df.reset_index(drop=True)

            except Exception as e:
                output.write(f"ERROR: {e}\n\n")

        output.write("=" * 80 + "\n")
        output.write("PANDAS pd.merge() JOIN RESULT\n")
        output.write("=" * 80 + "\n\n")
        output.write(pandas_join.to_string(index=False))
        output.write("\n\n")

        if sql_join_result is not None:
            equivalent = sql_join_result.equals(pandas_join)
        else:
            equivalent = False

        output.write("=" * 80 + "\n")
        output.write("SQL JOIN vs pandas pd.merge() EQUIVALENCE\n")
        output.write("=" * 80 + "\n\n")
        output.write(f"Equivalent: {equivalent}\n")

    conn.close()

    print("SQL queries executed successfully.")
    print("Output saved to: sql_output.txt")
    print(f"SQL JOIN and pandas pd.merge() equivalent: {equivalent}")

if __name__ == "__main__":
    main()