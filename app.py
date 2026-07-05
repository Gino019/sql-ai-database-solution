import argparse
import re
import sqlite3
from typing import Any, List, Tuple


DATABASE_NAME = "store.db"


QUESTION_TO_SQL = {
    "what is the total sales amount by category?": """
        SELECT category, SUM(quantity * price) AS total_sales
        FROM sales
        GROUP BY category;
    """,
    "which product has the highest revenue?": """
        SELECT product, quantity * price AS revenue
        FROM sales
        ORDER BY revenue DESC
        LIMIT 1;
    """,
    "how many units were sold by product?": """
        SELECT product, SUM(quantity) AS total_units
        FROM sales
        GROUP BY product;
    """,
    "show daily revenue.": """
        SELECT sale_date, SUM(quantity * price) AS daily_revenue
        FROM sales
        GROUP BY sale_date;
    """,
    "show all sales from technology category.": """
        SELECT id, product, category, quantity, price, sale_date
        FROM sales
        WHERE category = 'Technology';
    """,
}


def create_database() -> None:
    """Create a small SQLite database with sample sales data."""
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY,
        product TEXT NOT NULL,
        category TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        sale_date TEXT NOT NULL
    )
    """)

    cursor.execute("DELETE FROM sales")

    sample_data = [
        ("Lenovo Laptop", "Technology", 2, 2500.00, "2026-07-01"),
        ("Logitech Mouse", "Accessories", 5, 80.00, "2026-07-01"),
        ("Redragon Keyboard", "Accessories", 3, 150.00, "2026-07-02"),
        ("Samsung Monitor", "Technology", 1, 900.00, "2026-07-02"),
    ]

    cursor.executemany("""
    INSERT INTO sales(product, category, quantity, price, sale_date)
    VALUES (?, ?, ?, ?, ?)
    """, sample_data)

    connection.commit()
    connection.close()


def normalize_question(question: str) -> str:
    """Normalize the question to improve matching."""
    question = question.strip().lower()
    question = re.sub(r"\s+", " ", question)
    return question


def generate_sql_from_question(question: str) -> str:
    """
    Simulate a Text-to-SQL layer.

    In a real SQL AI Database Solution, this function could call an AI model
    such as an OpenAI model, a Hugging Face Text-to-SQL model, or a LangChain SQL agent.

    For this academic prototype, we use controlled examples so the program
    can run without API keys or internet access.
    """
    normalized = normalize_question(question)

    if normalized in QUESTION_TO_SQL:
        return QUESTION_TO_SQL[normalized].strip()

    # Basic keyword fallback for similar user questions
    if "category" in normalized and ("total" in normalized or "sales" in normalized):
        return QUESTION_TO_SQL["what is the total sales amount by category?"].strip()

    if "highest" in normalized and ("revenue" in normalized or "sale" in normalized):
        return QUESTION_TO_SQL["which product has the highest revenue?"].strip()

    if "units" in normalized and "product" in normalized:
        return QUESTION_TO_SQL["how many units were sold by product?"].strip()

    if "daily" in normalized and "revenue" in normalized:
        return QUESTION_TO_SQL["show daily revenue."].strip()

    if "technology" in normalized:
        return QUESTION_TO_SQL["show all sales from technology category."].strip()

    raise ValueError(
        "Question not supported in this demo. Try one of the example questions from README.md."
    )


def validate_sql(sql_query: str) -> bool:
    """
    Validate SQL before execution.

    This project allows only SELECT queries to avoid accidental data changes.
    """
    sql_clean = sql_query.strip().lower()

    blocked_keywords = [
        "insert",
        "update",
        "delete",
        "drop",
        "alter",
        "truncate",
        "create",
        "replace",
    ]

    if not sql_clean.startswith("select"):
        return False

    for keyword in blocked_keywords:
        if re.search(rf"\b{keyword}\b", sql_clean):
            return False

    return True


def execute_query(sql_query: str) -> Tuple[List[str], List[Tuple[Any, ...]]]:
    """Execute a validated SQL query and return columns + rows."""
    if not validate_sql(sql_query):
        raise ValueError("Query blocked for security reasons.")

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(sql_query)
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]

    connection.close()
    return columns, rows


def format_table(columns: List[str], rows: List[Tuple[Any, ...]]) -> str:
    """Format results as a simple console table without external dependencies."""
    if not rows:
        return "No results found."

    table = [tuple(columns)] + rows
    widths = [max(len(str(row[i])) for row in table) for i in range(len(columns))]

    header = "  ".join(str(columns[i]).ljust(widths[i]) for i in range(len(columns)))
    separator = "  ".join("-" * widths[i] for i in range(len(columns)))

    body_lines = []
    for row in rows:
        body_lines.append(
            "  ".join(str(row[i]).ljust(widths[i]) for i in range(len(columns)))
        )

    return "\n".join([header, separator] + body_lines)


def run_demo(question: str) -> None:
    """Run the full SQL AI demo workflow."""
    create_database()

    generated_sql = generate_sql_from_question(question)
    columns, rows = execute_query(generated_sql)

    print("\nUser question:")
    print(question)

    print("\nGenerated SQL:")
    print(generated_sql)

    print("\nResult:")
    print(format_table(columns, rows))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="SQL AI Database Solution demo using Python and SQLite."
    )
    parser.add_argument(
        "--question",
        type=str,
        default="What is the total sales amount by category?",
        help="Natural language question to convert into SQL.",
    )
    args = parser.parse_args()

    run_demo(args.question)


if __name__ == "__main__":
    main()
