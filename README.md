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

### Step 1 — Open terminal and go to the project folder

**PowerShell (Windows):**

```powershell
cd "c:\Users\Veerpal\Documents\My Web Sites\BankingTransactionApp"
```

**Command Prompt (Windows):**

```cmd
cd "c:\Users\Veerpal\Documents\My Web Sites\BankingTransactionApp"
```

### Step 2 — Check Python is installed

```powershell
python --version
```

You need **Python 3.6 or newer**. If `python` does not work, try:

```powershell
py main.py
```

---

### Option 1 — Run with a sample file (easiest)

Use the included test files to verify the app works.

**Sample 0** (deposit → withdraw → view history):

```powershell
Get-Content sample_input_0.txt | python main.py
```

**Sample 1** (deposit → withdraw → invalid type error):

```powershell
Get-Content sample_input_1.txt | python main.py
```

On **Command Prompt**, use:

```cmd
python main.py < sample_input_0.txt
python main.py < sample_input_1.txt
```

---

### Option 2 — Run interactively (type input yourself)

Start the program:

```powershell
python main.py
```

The program waits for you to type input. Press **Enter** after each line.

**Example — test invalid transaction type:**

Type these lines one at a time:

```
1
invalid_type
```

**Expected output:**

```
Error (400): Invalid transaction type 'invalid_type'. Accepted types: deposit, withdraw, view_transaction_history
```

**Example — full flow (deposit, withdraw, view history):**

```
3
deposit
500.0
withdraw
100.0
view_transaction_history
```

**Expected output:**

```
Transaction successful!
Updated account balance: 2000.0
Transaction successful!
Updated account balance: 1900.0
Type: deposit, Amount: 500.0, Balance: 2000.0
Type: withdraw, Amount: 100.0, Balance: 1900.0
```

---

### Input rules when typing manually

| Line | What to enter |
|------|----------------|
| 1 | Number of transactions (e.g. `3`) |
| Next | Transaction type |
| Next (only for `deposit` or `withdraw`) | Amount (e.g. `500.0`) |

**Remember:**
- `deposit` and `withdraw` need **2 lines** (type + amount)
- `view_transaction_history` and invalid types like `invalid_type` need **1 line only** (no amount)

---

### Run from VS Code / Cursor

1. Open the `BankingTransactionApp` folder in the editor
2. Open `main.py`
3. Click **Run** or press **F5**
4. Use the **Terminal** panel at the bottom to type your input when the program starts

---

### Quick reference

| What you want | Command |
|---------------|---------|
| Run interactively | `python main.py` |
| Test sample 0 | `Get-Content sample_input_0.txt \| python main.py` |
| Test sample 1 | `Get-Content sample_input_1.txt \| python main.py` |
| If `python` fails | `py main.py` |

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

Logs go to the console (stderr). By default, logging is set to **CRITICAL** so your main output stays clean when typing interactively. To see detailed logs during development, change the level in `main.py` from `logging.CRITICAL` to `logging.INFO`.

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


