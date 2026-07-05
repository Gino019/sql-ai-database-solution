# SQL AI Database Solution

A simple **SQL AI Database Solution** prototype using **Python + SQLite**.

This project demonstrates how a natural language question can be transformed into a safe SQL query and executed on a real database.  
It is designed as an academic example for a Text-to-SQL / SQL AI Database Solutions assignment.

---

## Project Idea

Many users need information from a database but do not know how to write SQL queries.  
This project shows a basic workflow where the user asks a question in natural language and the system generates a SQL query.

Example:

**Natural language question**

```text
What is the total sales amount by category?
```

**Generated SQL**

```sql
SELECT category, SUM(quantity * price) AS total_sales
FROM sales
GROUP BY category;
```

---

## Technologies Used

- Python 3
- SQLite
- SQL
- Text-to-SQL concept
- Safe query validation

---

## Repository Structure

```text
sql-ai-database-solution/
│
├── app.py
├── sample_database.sql
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── docs/
│   ├── article.md
│   ├── architecture.md
│   └── video-script.md
│
└── tests/
    └── test_validation.py
```

---

## How It Works

The project follows this process:

```text
User question
     ↓
Text-to-SQL generation
     ↓
SQL validation
     ↓
SQLite execution
     ↓
Result displayed to the user
```

The application creates a sample sales database with products, categories, quantities, prices, and sale dates.

---

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/sql-ai-database-solution.git
cd sql-ai-database-solution
```

2. Run the application:

```bash
python app.py
```

3. Or run a custom question:

```bash
python app.py --question "What is the total sales amount by category?"
```

---

## Supported Example Questions

You can test the application with these questions:

```text
What is the total sales amount by category?
Which product has the highest revenue?
How many units were sold by product?
Show daily revenue.
Show all sales from Technology category.
```

---

## Example Output

```text
User question:
What is the total sales amount by category?

Generated SQL:
SELECT category, SUM(quantity * price) AS total_sales
FROM sales
GROUP BY category;

Result:
category     total_sales
-----------  -----------
Accessories  850.0
Technology   5900.0
```

---

## Security Validation

The system only allows `SELECT` queries.

The following dangerous SQL operations are blocked:

```text
INSERT
UPDATE
DELETE
DROP
ALTER
TRUNCATE
CREATE
REPLACE
```

This is important because an AI-generated SQL query should not be executed directly without validation.

---

## Academic Purpose

This project is not a full production AI system.  
It is a simple prototype that demonstrates the architecture and logic behind a SQL AI Database Solution.

In a real system, the Text-to-SQL generation layer could be replaced by:

- OpenAI API
- Hugging Face Text-to-SQL model
- LangChain SQL Agent
- Local LLM model

---

## Author

Created for the assignment:

**Research Team Work N° 01: SQL AI Database Solutions**
