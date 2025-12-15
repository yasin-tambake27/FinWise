# report.py
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB = "expenses.db"

def monthly_summary(month, year):
    conn = sqlite3.connect(DB)

    income_df = pd.read_sql_query(
    f"SELECT amount FROM income WHERE substr(date, 4, 2) = '{month:02d}' AND substr(date, 7, 4) = '{year}'",
    conn
    )
    expense_df = pd.read_sql_query(
    f"SELECT amount, category FROM expense WHERE substr(date, 4, 2) = '{month:02d}' AND substr(date, 7, 4) = '{year}'",
    conn
    )

    conn.close()

    total_income = income_df['amount'].sum() if not income_df.empty else 0
    total_expense = expense_df['amount'].sum() if not expense_df.empty else 0
    balance = total_income - total_expense

    summary = {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    }

    return summary


def pie_chart(month, year):
    conn = sqlite3.connect(DB)

    df = pd.read_sql_query(
        f"SELECT amount, category FROM expense WHERE substr(date, 4, 2) = '{month:02d}' AND substr(date, 7,4) = '{year}'",
        conn
    )
    conn.close()

    if df.empty:
        print("❗ No expenses to plot for this month.")
        return

    category_sum = df.groupby("category")["amount"].sum()
    category_sum.plot(kind="pie", autopct="%1.1f%%")
    plt.title(f"Expense Distribution - {month:02d}/{year}")
    plt.show()
