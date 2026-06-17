"""
Banking Transaction Simulator

Reads transaction commands from input and prints results.
Starting balance: 1500.0
"""

import logging
import sys

from bank_account import BankAccount
from exceptions import BankingError

# Logging goes to stderr; CRITICAL keeps interactive output clean.
logging.basicConfig(
    level=logging.CRITICAL,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def read_transaction_count():
    """Read and validate the number of transactions."""
    try:
        count = int(input().strip())
        if count < 1 or count > 1000:
            raise ValueError("Transaction count must be between 1 and 1000.")
        return count
    except ValueError as error:
        logger.error("Invalid transaction count: %s", error)
        print(f"Error: Invalid input. {error}")
        sys.exit(1)


def read_transaction_line():
    """Read one line of input safely."""
    try:
        return input().strip()
    except EOFError:
        logger.error("Unexpected end of input.")
        print("Error: Not enough input lines.")
        sys.exit(1)


def run_transactions():
    """Main loop: read commands and process each transaction."""
    transaction_count = read_transaction_count()
    account = BankAccount(initial_balance=1500.0)

    for index in range(transaction_count):
        transaction_type = read_transaction_line()
        logger.info("Processing transaction %s: type=%s", index + 1, transaction_type)

        # deposit/withdraw need an amount on the next line; others use one line only.
        if transaction_type in ("deposit", "withdraw"):
            transaction_amount = read_transaction_line()
        else:
            transaction_amount = None

        try:
            output_lines = account.process_transaction(transaction_amount, transaction_type)
            for line in output_lines:
                print(line)
        except BankingError as error:
            logger.error("Transaction failed: %s", error.message)
            print(f"Error ({error.status_code}): {error.message}")


if __name__ == "__main__":
    try:
        run_transactions()
    except KeyboardInterrupt:
        logger.info("Program stopped by user.")
        sys.exit(0)
    except Exception as error:
        logger.exception("Unexpected error: %s", error)
        print(f"Error: An unexpected problem occurred. {error}")
        sys.exit(1)
