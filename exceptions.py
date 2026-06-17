"""Custom exceptions for the banking transaction app."""


class BankingError(Exception):
    """Base exception for all banking-related errors."""

    def __init__(self, message, status_code=400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class InsufficientFundsError(BankingError):
    """Raised when a withdrawal amount exceeds the account balance."""

    def __init__(self, transaction_amount, balance):
        message = (
            f"Not enough funds to withdraw {transaction_amount}. "
            f"Current balance: {balance}"
        )
        super().__init__(message, status_code=400)


class InvalidTransactionType(BankingError):
    """Raised when an unsupported transaction type is used."""

    def __init__(self, transaction_type):
        message = (
            f"Invalid transaction type '{transaction_type}'. "
            "Accepted types: deposit, withdraw, view_transaction_history"
        )
        super().__init__(message, status_code=400)
