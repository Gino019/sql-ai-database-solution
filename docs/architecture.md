# Architecture

This project represents a simple SQL AI Database Solution prototype.

## Main Components

## 1. Natural Language Input

The user writes a question such as:

```text
What is the total sales amount by category?
```

## 2. Text-to-SQL Layer

The system converts the natural language question into a SQL query.

In this prototype, the function `generate_sql_from_question()` simulates this behavior using controlled examples.

In a real-world project, this layer could use:

- OpenAI API
- Hugging Face Text-to-SQL model
- LangChain SQL Agent
- Local LLM model

## 3. SQL Validation Layer

Before executing the SQL query, the system validates it.

The function `validate_sql()` only allows `SELECT` statements and blocks dangerous keywords.

## 4. Database Layer

The project uses SQLite and a sample table called `sales`.

## 5. Result Layer

The system executes the query and prints the result in table format.

## Workflow

```text
Natural language question
        ↓
SQL generation
        ↓
SQL validation
        ↓
SQLite query execution
        ↓
Result table
```

## Security Principle

AI-generated SQL should never be executed directly without validation.

For safety, this demo allows only read-only queries.
