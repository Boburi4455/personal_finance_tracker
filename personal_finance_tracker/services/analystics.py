import numpy as np

class Analytics:

    @staticmethod
    def total_expenses(transactions):
        expenses = [t.amount for t in transactions if t.type == "expense"]
        return np.sum(expenses)

    @staticmethod
    def total_income(transactions):
        income = [t.amount for t in transactions if t.type == "income"]
        return np.sum(income)

    @staticmethod
    def average_expense(transactions):
        expenses = [t.amount for t in transactions if t.type == "expense"]
        return np.mean(expenses) if expenses else 0
