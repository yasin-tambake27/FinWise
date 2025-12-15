# tracker.py
import sqlite3

def add_income(amount, date, note):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO income (amount, date, note) VALUES (?, ?, ?)",
                   (amount, date, note))
    conn.commit()
    conn.close()

def add_expense(amount, category, date, note):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO expense (amount, category, date, note) VALUES (?, ?, ?, ?)",
                   (amount, category, date, note))
    conn.commit()
    conn.close()
