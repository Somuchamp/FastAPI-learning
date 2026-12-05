import sqlite3
conn =sqlite3.connect("employees.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
id INTEGER PRIMARY KEY,
name TEXT NOT NULL,
department TEXT NOT NULL
)

""")


conn.close