
import csv
import sqlite3

conn = sqlite3.connect("hr.db")

conn.execute("DROP TABLE IF EXISTS employees")

conn.execute("""
    CREATE TABLE employees (
        employee_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        joining_date TEXT NOT NULL,
        leave_balance INTEGER NOT NULL CHECK (leave_balance >= 0)
    )
""")

with open("data/employees.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        conn.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?)",
            (
                row["employee_id"],
                row["name"],
                row["joining_date"],
                int(row["leave_balance"]),
            ),
        )

conn.commit()

print(conn.execute("SELECT * FROM employees").fetchall())

conn.close()
