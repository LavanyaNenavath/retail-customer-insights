"""Run all business questions locally without a database server using SQLite."""
import sqlite3
from pathlib import Path
import pandas as pd
from analysis import ROOT, DATA, REPORTS, clean_data

def run():
    clean = clean_data(pd.read_csv(DATA / "customer_shopping_behavior.csv"))
    output = REPORTS / "sql"
    output.mkdir(parents=True, exist_ok=True)
    sql = (ROOT / "sql" / "business_questions.sql").read_text()
    statements = [q.strip() for q in sql.split(";") if q.strip()]
    with sqlite3.connect(":memory:") as db:
        clean.to_sql("customer", db, index=False)
        for i, query in enumerate(statements, start=1):
            result = pd.read_sql_query(query, db)
            result.to_csv(output / f"q{i:02}.csv", index=False)
            print(f"Q{i:02}: {len(result)} result rows")
        return len(statements)

if __name__ == "__main__":
    run()
