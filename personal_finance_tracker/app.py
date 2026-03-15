from flask import Flask, render_template, request, redirect
import sqlite3
from database import create_tables, DB_NAME
from models.transaction import Transaction
from services.analytics import Analytics
from datetime import datetime

app = Flask(__name__)
create_tables()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    if request.method == "POST":
        amount = request.form["amount"]
        category = request.form["category"]
        type = request.form["type"]
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect(DB_NAME)
        conn.execute(
            "INSERT INTO transactions (amount, category, type, date) VALUES (?, ?, ?, ?)",
            (amount, category, type, date)
        )
        conn.commit()
        conn.close()
        return redirect("/dashboard")
    return render_template("add_transaction.html")

@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT amount, category, type, date FROM transactions")
    rows = cursor.fetchall()
    conn.close()

    transactions = [Transaction(amount, category, type, date) for amount, category, type, date in rows]

    total_income = Analytics.total_income(transactions)
    total_expenses = Analytics.total_expenses(transactions)
    average_expense = Analytics.average_expense(transactions)

    categories = {}
    for t in transactions:
        if t.type == "expense":
            categories[t.category] = categories.get(t.category, 0) + t.amount

    return render_template("dashboard.html",
                           total_income=total_income,
                           total_expenses=total_expenses,
                           average_expense=average_expense,
                           transactions=transactions,
                           categories=categories)

if __name__ == "__main__":
    app.run(debug=True)
