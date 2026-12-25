
import sqlite3


def get_employee(employee_id):
    conn = sqlite3.connect("hr.db")
    conn.row_factory = sqlite3.Row

    query = "SELECT * FROM employees WHERE employee_id = ?"

    row = conn.execute(query, (employee_id,)).fetchone()
    conn.close()

    return dict(row) if row else None
