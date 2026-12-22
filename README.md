# Personal Expense Calculator

A simple, beginner-friendly command-line Python program that records a monthly budget and multiple expenses, calculates spending totals and statistics, and warns you when spending exceeds your budget.

### Table of Contents

- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Project Features](#project-features)
- [Project Architecture](#project-architecture)
- [Python Concepts Used](#python-concepts-used)
- [Functions and Exception Handling](#functions-and-exception-handling)
- [Algorithm Overview](#algorithm-overview)
- [Time and Space Complexity](#time-and-space-complexity)
- [Project Structure](#project-structure)
- [Installation and Execution](#installation-and-execution)
- [Step-by-Step Input Guide](#step-by-step-input-guide)
- [Sample Input and Output](#sample-input-and-output)
- [Verified Output Test Cases](#verified-output-test-cases)
- [Conclusion](#conclusion)

---

## Problem Statement

Many students and working individuals find it difficult to track where their money goes each month. Without a clear record of expenses, it is easy to overspend and exceed a planned budget.

This project solves that problem with a simple Python program that records expenses, calculates spending, and checks whether the monthly budget is being followed.

---

## Project Objectives

- Accept a valid monthly budget greater than zero.
- Record multiple expenses with amount, category, and a short description.
- Calculate total expenditure, remaining budget, and average expense.
- Identify the highest individual expense.
- Display category-wise spending totals.
- Warn the user when expenditure exceeds the budget.
- Demonstrate core Python concepts (lists, loops, conditions, and arithmetic) and analyse the program's time and space complexity.

---

## Project Features

1. Accepts a monthly budget (rejects `0` or negative values).
2. Accepts each expense amount (rejects `0` or negative values).
3. Accepts an expense category (such as `Food`, `Rent`, `Travel`, or `Books`).
4. Accepts a short description for each expense.
5. Allows multiple expenses to be entered in one session using a loop.
6. Calculates total expenditure.
7. Calculates remaining budget (`budget - total`).
8. Displays category-wise expense totals.
9. Finds the highest individual expense along with its description and category.
10. Calculates average expense.
11. Displays a warning when spending exceeds the budget (plus messages for exact match or staying within budget).
12. Prints a complete summary of all expenses entered during the session.

---

## Project Architecture

The program follows a simple linear five-stage flow:

```text
User Input → Expense Storage (Lists) → Calculations → Budget Check → Summary Output
```

| Stage | Description |
|---|---|
| **1. User Input** | `get_monthly_budget()`, `ask_yes_no()`, and `add_expense()` read a positive budget, validate `y/n` choices, and collect valid expense entries until the user stops (`n`). |
| **2. Expense Storage (Lists)** | Stores each expense in three parallel lists (`amounts`, `categories`, `descriptions`), linked by index. |
| **3. Calculations** | `calculate_summary()` and `get_category_totals()` compute total expenditure, remaining budget, average expense, highest expense, and category-wise totals. |
| **4. Budget Check** | `display_report()` uses `if-elif-else` to compare `total` against `budget`. |
| **5. Summary Output** | `display_report()` prints all expenses, category-wise totals, summary figures, and the budget status message inside `main()`. |

---

## Python Concepts Used

| Concept | Where It Is Used in `main.py` |
|---|---|
| **`input()` and `print()`** | Reads user input and displays results. |
| **Variables** | Stores `budget`, `total`, `remaining`, `average`, highest expense details, and loop controls. |
| **Modular Functions** | `get_monthly_budget()`, `ask_yes_no()`, `add_expense()`, `get_category_totals()`, `calculate_summary()`, `display_report()`, and `main()`. |
| **Exception Handling** | `try / except / else / finally` handling `ValueError`, `ZeroDivisionError`, and `KeyboardInterrupt`. |
| **Parallel Lists** | `amounts`, `categories`, and `descriptions` store expense records; `category_names` and `category_totals` store category totals. |
| **Dictionary** | `calculate_summary()` returns summary values as a dictionary passed to `display_report()`. |
| **`while` loop** | Validates positive numbers, validates `y/n` input, and repeats expense entry until the user enters `n`. |
| **`for` loop** | Sums amounts, finds the highest expense, groups categories, and prints lists. |
| **`if-elif-else`** | Checks whether a category already exists and prints the budget status message. |
| **Arithmetic operators** | `+` (total), `-` (remaining budget and excess), `/` (average). |

No external libraries, classes, databases, or web frameworks are used.

---

## Functions and Exception Handling

### Modular Functions in `main.py`

| Function | Parameters | Returns | Responsibility |
|---|---|---|---|
| `get_monthly_budget()` | None | `float` | Reads and validates a positive monthly budget using `try / except ValueError / else`. |
| `ask_yes_no(prompt)` | `prompt` | `str` (`"y"` or `"n"`) | Repeats until the user enters a valid yes/no choice. |
| `add_expense(amounts, categories, descriptions)` | 3 lists | None (updates lists) | Reads and validates one expense amount (`> 0`), category (default `"General"`), and description (default `"No description"`), then appends them. |
| `get_category_totals(amounts, categories)` | 2 lists | `(category_names, category_totals)` | Groups and sums expenses by category using parallel lists. |
| `calculate_summary(budget, amounts, categories, descriptions)` | `budget`, 3 lists | `dict` | Calculates `total`, `remaining`, `average` (with `ZeroDivisionError` handling), highest expense, and category-wise totals. |
| `display_report(budget, amounts, categories, descriptions, summary)` | `budget`, 3 lists, `summary` | None | Prints all expenses, category totals, final summary, and budget status message. |
| `main()` | None | None | Coordinates program execution inside `try / except KeyboardInterrupt / else / finally`. |

### Exception Handling (`try / except / else / finally`)

| Exception | Where Handled | Purpose |
|---|---|---|
| `ValueError` | `get_monthly_budget()`, `add_expense()` | Catches non-numeric text (e.g., `"abc"`) and numbers `<= 0`, printing a clear message and re-prompting. `else` runs only for valid positive input. |
| `ZeroDivisionError` | `calculate_summary()` | Catches division by zero when `0` expenses are recorded, sets average to `0.0` and highest expense to `"None"`. `else` finds the highest expense only when `len(amounts) > 0`; `finally` always prints `"Summary calculation completed."`. |
| `KeyboardInterrupt` | `main()` | Handles `Ctrl+C` cleanly without a traceback. `else` prints session completion only when uninterrupted; `finally` always prints the goodbye message. |

---

## Algorithm Overview

1. Call `get_monthly_budget()` to read and validate a monthly budget (`> 0`) using `try / except ValueError / else`.
2. Create empty parallel lists for `amounts`, `categories`, and `descriptions`.
3. Call `ask_yes_no()` to ask whether to add an expense. While the answer is `"y"`, call `add_expense()` (validating `amount > 0` with `try / except ValueError / else`) and ask again.
4. Call `calculate_summary()` to compute `total` and `remaining`, calculate `average` safely with `try / except ZeroDivisionError / else / finally` (finding the highest expense in `else`), and call `get_category_totals()`.
5. Call `display_report()` to print all expenses, category-wise totals, the final summary, and the budget status message.
6. Wrap the entire session in `main()` using `try / except KeyboardInterrupt / else / finally` for clean `Ctrl+C` exit and final goodbye output.

For the complete problem definition, variables table, numbered steps, and flowchart, see [algorithm.md](algorithm.md).

---

## Time and Space Complexity

**Time complexity** measures how the number of steps grows as the number of expenses (`n`) increases. **Space complexity** measures how much memory grows with `n`. Let `k` be the number of unique categories (`k <= n`).

| Part of `main.py` | Complexity | Short Reason |
|---|---|---|
| Add one expense (`append`) | `O(1)` amortized | Adds one record to the end of each list. |
| Core summary (total, average, highest, display) | `O(n)` | Each passes through all `n` expenses once. |
| Category-wise calculation (`main.py` with two lists) | `O(n × k)` | Scans `category_names` (size `k`) for each expense. Acts like `O(n)` when `k` is small; `O(n²)` worst case if all `n` expenses are unique categories. |
| Category-wise calculation (dictionary alternative) | `O(n)` average | Assumes average `O(1)` dictionary lookup and update. |
| Complete interactive program | `O(n + r + n × k)` | Depends on `n` expenses entered and `r` invalid-input retries (`<= 0`, non-numeric text, or invalid `y/n`). |
| **Space complexity** | **`O(n)`** | Stores `n` expenses and `k` unique categories (`k <= n`). |

For the full explanation — including definitions of `O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, and `O(n²)`, why `O(n)` is suitable, why other complexities are unnecessary, and the list-vs-dictionary trade-off — see **[Time Complexity Analysis](algorithm.md#7-time-complexity-analysis)** and **[Space Complexity Analysis](algorithm.md#8-space-complexity-analysis)** in `algorithm.md`.

---

## Project Structure

```text
Personal-Expenses-Calculator/
│
├── main.py
├── README.md
├── algorithm.md
└── .gitignore
```

- `main.py` — Complete executable Python program.
- `README.md` — Project documentation and beginner-friendly guide.
- `algorithm.md` — Detailed algorithm, flowchart, and time/space complexity analysis.
- `.gitignore` — Excludes generated Python cache and virtual environment files.

---

## Installation and Execution

### 1. Install Python

1. Open your browser and visit [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Download the latest Python 3 installer.
3. Run the installer. On Windows, tick **Add python.exe to PATH** at the bottom before clicking **Install Now**.

### 2. Open the Project

1. Open **VS Code** (or your file manager).
2. Click **File → Open Folder...** and select `Personal-Expenses-Calculator`.

### 3. Open the Terminal

- **In VS Code:** Click **Terminal → New Terminal**.
- **Outside VS Code:** Open **Command Prompt** (Windows) or **Terminal** (macOS/Linux) and run:

  ```text
  cd path/to/Personal-Expenses-Calculator
  ```

### 4. Run `main.py`

```text
python main.py
```

If `python` is not recognized on macOS or Linux, run:

```text
python3 main.py
```

---

## Step-by-Step Input Guide

### Enter the Monthly Budget

1. The program shows: `Enter your monthly budget:`
2. Type a number only (no `Rs.`, `$`, or commas), such as `5000`, and press **Enter**.
3. Non-numeric input (like `abc`) or values `<= 0` trigger a clear `ValueError` message and ask again.
4. Once accepted, the program prints `Monthly budget accepted: 5000.0`.

### Enter Each Expense

1. **Do you want to add an expense? (y/n):** Enter `y` to add expenses or `n` to skip directly to the summary (`0` expenses). Invalid choices re-prompt.
2. **Enter expense amount:** Type a positive number (e.g., `1200` or `50.5`) and press **Enter**. Non-numeric text or values `<= 0` trigger a `ValueError` message and ask again.
3. **Enter expense category:** Type a category name such as `Food`, `Rent`, `Travel`, or `Books` (blank input defaults to `General`). Use consistent capitalization because categories are case-sensitive.
4. **Enter short description:** Type a brief note (e.g., `Mess bill`; blank input defaults to `No description`) and press **Enter**.
5. **Add another expense? (y/n):** Type `y` (or `Y`) to add another expense, or `n` to stop and view the summary.

> You can press **Ctrl+C** at any prompt to exit safely without a traceback crash.

### View the Summary

Right after typing `n` and pressing **Enter**, the program prints:

1. `Summary calculation completed.` (from `calculate_summary()`'s `finally` block).
2. **All Expenses** — numbered list of all entered items (or `No expenses were recorded.`).
3. **Category-wise Expenses** — total spending per category (or `No categories to display.`).
4. **Final Expense Summary** — monthly budget, total expenditure, remaining budget, average expense (`0.0` if `0` expenses), and highest expense (`None` if `0` expenses).
5. **Budget Message** — warning if over budget, note if exact budget is used, or positive message if within budget.
6. `Session completed successfully.` and `Thank you for using Personal Expense Calculator. Goodbye!`.

---

## Sample Input and Output

### Sample Input

Enter these lines one by one, pressing **Enter** after each line:

```text
5000
y
2000
Rent
Room rent
y
1200
Food
Mess bill
y
800
Travel
Bus pass
y
500
Food
Snacks
y
1000
Books
Textbooks
n
```

| Item | Amount | Category | Description |
|---|---|---|---|
| Monthly Budget | 5000 | — | — |
| Expense 1 | 2000 | Rent | Room rent |
| Expense 2 | 1200 | Food | Mess bill |
| Expense 3 | 800 | Travel | Bus pass |
| Expense 4 | 500 | Food | Snacks |
| Expense 5 | 1000 | Books | Textbooks |

### Sample Output

```text
Personal Expense Calculator
Enter your monthly budget: 5000
Monthly budget accepted: 5000.0
Do you want to add an expense? (y/n): y
Enter expense amount: 2000
Enter expense category: Rent
Enter short description: Room rent
Expense added successfully.
Add another expense? (y/n): y
Enter expense amount: 1200
Enter expense category: Food
Enter short description: Mess bill
Expense added successfully.
Add another expense? (y/n): y
Enter expense amount: 800
Enter expense category: Travel
Enter short description: Bus pass
Expense added successfully.
Add another expense? (y/n): y
Enter expense amount: 500
Enter expense category: Food
Enter short description: Snacks
Expense added successfully.
Add another expense? (y/n): y
Enter expense amount: 1000
Enter expense category: Books
Enter short description: Textbooks
Expense added successfully.
Add another expense? (y/n): n
Summary calculation completed.

All Expenses:
1 - Room rent | Rent | 2000.0
2 - Mess bill | Food | 1200.0
3 - Bus pass | Travel | 800.0
4 - Snacks | Food | 500.0
5 - Textbooks | Books | 1000.0

Category-wise Expenses:
Rent : 2000.0
Food : 1700.0
Travel : 800.0
Books : 1000.0

Final Expense Summary:
Monthly Budget: 5000.0
Total Expenditure: 5500.0
Remaining Budget: -500.0
Average Expense: 1100.0
Highest Expense: 2000.0 - Room rent - Rent

Warning: You have exceeded your budget by 500.0

Session completed successfully.
Thank you for using Personal Expense Calculator. Goodbye!
```

---

## Verified Output Test Cases

All 5 test cases were executed directly against `main.py` using automated exact-output comparison (`actual == expected`):

| Test Case | Scenario | Input | Expected Output (Summary) | Actual Output (Summary) | Status |
|---|---|---|---|---|---|
| 1 | Normal valid input (under budget) | `5000`, `y`, `1500/Rent/Room rent`, `y`, `800/Food/Mess bill`, `y`, `400/Food/Snacks`, `y`, `300/Travel/Bus pass`, `n` | Total `3000.0`, Remaining `2000.0`, Avg `750.0`, Highest `1500.0 - Room rent - Rent`, Food `1200.0`, within budget | Exact match | **PASS** |
| 2 | Valid input (budget overspending) | `2000`, `y`, `1400/Rent/Hostel fee`, `y`, `900/Food/Groceries`, `n` | Total `2300.0`, Remaining `-300.0`, Avg `1150.0`, Highest `1400.0 - Hostel fee - Rent`, warning exceeded by `300.0` | Exact match | **PASS** |
| 3 | Boundary/special input (empty defaults + exact budget) | `1000`, `y`, `1000`, `""`, `""`, `n` | Defaults to `General` / `No description`; Total `1000.0`, Remaining `0.0`, Avg `1000.0`, Highest `1000.0 - No description - General`, full budget used | Exact match | **PASS** |
| 4 | Invalid input (`ValueError` handling) | `abc`, `-500`, `2000`, `y`, `xyz`, `0`, `500/Food/Lunch`, `n` | Rejects `abc`, `-500`, `xyz`, `0` with `ValueError` messages; Total `500.0`, Remaining `1500.0`, Avg `500.0`, Highest `500.0 - Lunch - Food` | Exact match | **PASS** |
| 5 | Exceptional input (`ZeroDivisionError`, 0 expenses) | `3000`, `n` | Catches `ZeroDivisionError`, Avg `0.0`, `finally` prints `Summary calculation completed.`, Remaining `3000.0`, Highest `None` | Exact match | **PASS** |

Additionally, `KeyboardInterrupt` (`Ctrl+C` during `Enter expense amount: `) was executed and verified: prints `Program interrupted by user (Ctrl+C). Exiting safely...`, skips `else`, and runs `finally` (`Thank you for using Personal Expense Calculator. Goodbye!`) — **PASS**.

---

## Conclusion

The **Personal Expense Calculator** provides a clean, beginner-friendly way to record expenses, monitor a monthly budget, and practise fundamental Python concepts. Combined with the detailed flowchart and time/space complexity analysis in [algorithm.md](algorithm.md), the project explains not only what the program does, but also how it works, why the algorithm is suitable, and how efficiently it performs.
