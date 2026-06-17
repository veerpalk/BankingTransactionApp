# Banking Transaction App

A simple Python program that simulates a bank account. You can deposit money, withdraw money, and view past transactions. The app includes error handling, logging, and custom exceptions.

**Starting account balance:** `1500.0`

---

## Requirements

- Python 3.6 or newer
- No extra packages needed (uses only the Python standard library)

---

## Project Files

| File | What it does |
|------|--------------|
| `main.py` | Starts the program, reads input, prints output |
| `bank_account.py` | `BankAccount` class — handles deposits, withdrawals, and history |
| `transaction.py` | `Transaction` class — stores one deposit or withdrawal record |
| `exceptions.py` | Custom errors for invalid types and insufficient funds |
| `sample_input_0.txt` | Sample test input (deposit, withdraw, view history) |
| `sample_input_1.txt` | Sample test input (includes an invalid transaction type) |

---

## How to Run

### Option 1 — Use a sample file (recommended for testing)

Open PowerShell in this folder and run:

```powershell
Get-Content sample_input_0.txt | python main.py
```

To hide log messages and show only program output:

```powershell
Get-Content sample_input_0.txt | python main.py 2>$null
```

### Option 2 — Type input yourself

```powershell
python main.py
```

Then type your transactions when prompted.

---

## Input Format

**Line 1:** Number of transactions (`n`), where `1 ≤ n ≤ 1000`

**Next lines:** One transaction per step

| Transaction type | Lines needed | Example |
|------------------|--------------|---------|
| `deposit` | 2 lines (type + amount) | `deposit` then `500.0` |
| `withdraw` | 2 lines (type + amount) | `withdraw` then `100.0` |
| `view_transaction_history` | 1 line only | `view_transaction_history` |
| Invalid type | 1 line only | `invalid_type` |

**Rules:**
- Amounts must be positive numbers (given as strings, e.g. `500.0`)
- Account balance is never negative

### Example input

```
3
deposit
130000.0
withdraw
3400.0
view_transaction_history
```

---

## Output Format

### Successful deposit or withdraw

```
Transaction successful!
Updated account balance: 131500.0
```

### View transaction history

Each past transaction is printed on its own line:

```
Type: deposit, Amount: 130000.0, Balance: 131500.0
Type: withdraw, Amount: 3400.0, Balance: 128100.0
```

### Errors

Errors use status code `400`:

```
Error (400): Not enough funds to withdraw 2000.0. Current balance: 1500.0
```

```
Error (400): Invalid transaction type 'invalid_type'. Accepted types: deposit, withdraw, view_transaction_history
```

---

## Transaction Types

### `deposit`
- Adds the amount to the balance
- Saves the transaction in history
- Prints success message and new balance

### `withdraw`
- Removes the amount from the balance (only if enough money is available)
- Saves the transaction in history
- Raises `InsufficientFundsError` if balance is too low

### `view_transaction_history`
- Shows all completed deposits and withdrawals
- Does not change the balance

---

## Classes

### `Transaction`
Stores one record in history.

- **Attributes:** `transaction_type`, `amount`, `balance`
- **`__str__`:** Returns `"Type: deposit, Amount: 500.0, Balance: 2000.0"`

### `BankAccount`
Manages the account.

- **`__init__(initial_balance)`** — Creates account (default balance: `1500.0`)
- **`process_transaction(transaction_amount, transaction_type)`** — Runs deposit, withdraw, or history view

---

## Custom Exceptions

| Exception | When it happens | Message example |
|-----------|-----------------|-----------------|
| `InsufficientFundsError` | Withdraw amount > balance | `Not enough funds to withdraw 2000.0. Current balance: 1500.0` |
| `InvalidTransactionType` | Unknown transaction type | `Invalid transaction type 'bad_type'. Accepted types: deposit, withdraw, view_transaction_history` |

Both exceptions have `status_code = 400`.

---

## Logging

The app uses Python’s built-in `logging` module:

- **INFO** — Account created, deposits, withdrawals, history viewed
- **WARNING** — Invalid type or failed withdrawal
- **ERROR** — Transaction failed or bad input

Logs go to the console (stderr). They do not affect the main output used for grading.

---

## Sample Test Cases

### Sample 0 — deposit, withdraw, view history

**Input** (`sample_input_0.txt`):

```
3
deposit
130000.0
withdraw
3400.0
view_transaction_history
```

**Expected output:**

```
Transaction successful!
Updated account balance: 131500.0
Transaction successful!
Updated account balance: 128100.0
Type: deposit, Amount: 130000.0, Balance: 131500.0
Type: withdraw, Amount: 3400.0, Balance: 128100.0
```

**What happened:**  
1500 + 130000 = 131500 → withdraw 3400 → balance 128100 → history shows both transactions.

---

### Sample 1 — invalid transaction type

**Input** (`sample_input_1.txt`):

```
3
deposit
500.0
withdraw
1000.0
invalid_type
```

**Expected output:**

```
Transaction successful!
Updated account balance: 2000.0
Transaction successful!
Updated account balance: 1000.0
Error (400): Invalid transaction type 'invalid_type'. Accepted types: deposit, withdraw, view_transaction_history
```

**What happened:**  
1500 + 500 = 2000 → withdraw 1000 → balance 1000 → `invalid_type` triggers an error.

---

## Quick Reference

```
python main.py                    → Run interactively
Get-Content sample_input_0.txt | python main.py   → Run sample 0
Get-Content sample_input_1.txt | python main.py   → Run sample 1
```

---

## Author Notes

This project was built for a Python assignment on banking transactions with exception handling. Code is kept simple and easy to read, with comments only where needed.
