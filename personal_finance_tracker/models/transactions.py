class Transaction:
    def __init__(self, amount, category, type, date):
        self.amount = float(amount)
        self.category = category
        self.type = type
        self.date = date

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "type": self.type,
            "date": self.date
        }
