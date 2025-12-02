import sqlite3

conn = sqlite3.connect('banco2.db')

cursor = conn.cursor()

cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS alunos (
        matricula INTEGER NOT NULL PRIMARY KEY,
        nome TEXT NOT NULL,
        nota REAL NOT NULL
    );
""")
