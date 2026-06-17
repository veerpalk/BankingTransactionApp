"""Bank account logic for processing transactions."""

import logging

from exceptions import InsufficientFundsError, InvalidTransactionType
from transaction import Transaction

logger = logging.getLogger(__name__)

VALID_TYPES = ("deposit", "withdraw", "view_transaction_history")


class BankAccount:
    """Manages balance and transaction history."""

    def __init__(self, initial_balance=1500.0):
        self.balance = float(initial_balance)
        self.transaction_history = []
        logger.info("Account created with balance: %s", self.balance)

    def process_transaction(self, transaction_amount, transaction_type):
        """
        Process a deposit, withdrawal, or history view.
        Returns a list of output lines for the caller to print.
        """
        if transaction_type not in VALID_TYPES:
            logger.warning("Invalid transaction type requested: %s", transaction_type)
            raise InvalidTransactionType(transaction_type)

        if transaction_type == "view_transaction_history":
            logger.info("Viewing transaction history (%s records)", len(self.transaction_history))
            return [str(record) for record in self.transaction_history]

        amount = float(transaction_amount)

        if transaction_type == "deposit":
            self.balance += amount
            self.transaction_history.append(Transaction("deposit", amount, self.balance))
            logger.info("Deposit of %s completed. New balance: %s", amount, self.balance)
            return self._success_response()

        if transaction_type == "withdraw":
            if amount > self.balance:
                logger.warning(
                    "Withdrawal failed: amount=%s, balance=%s", amount, self.balance
                )
                raise InsufficientFundsError(transaction_amount, self.balance)

            self.balance -= amount
            self.transaction_history.append(Transaction("withdraw", amount, self.balance))
            logger.info("Withdrawal of %s completed. New balance: %s", amount, self.balance)
            return self._success_response()

        # Should not reach here because invalid types are checked above.
        raise InvalidTransactionType(transaction_type)

    def _success_response(self):
        """Standard success messages for deposit and withdraw."""
        return [
            "Transaction successful!",
            f"Updated account balance: {self.balance}",
        ]
