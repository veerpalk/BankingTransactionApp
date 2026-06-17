"""Transaction model for recording account activity."""


class Transaction:
    """Stores one completed deposit or withdrawal."""

    def __init__(self, transaction_type, amount, balance):
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance = balance

    def __str__(self):
        return (
            f"Type: {self.transaction_type}, "
            f"Amount: {self.amount}, "
            f"Balance: {self.balance}"
        )
