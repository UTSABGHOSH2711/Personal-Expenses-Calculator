# Personal Expense Calculator

A simple, beginner-friendly command-line Python program that records a monthly budget and multiple expenses, calculates spending totals and statistics, and warns you when spending exceeds your budget.

### Table of Contents

- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Project Features](#project-features)
- [Project Architecture](#project-architecture)
- [Python Concepts Used](#python-concepts-used)
- [Algorithm Overview](#algorithm-overview)
- [Time and Space Complexity](#time-and-space-complexity)
- [Project Structure](#project-structure)
- [Installation and Execution](#installation-and-execution)
- [Step-by-Step Input Guide](#step-by-step-input-guide)
- [Sample Input and Output](#sample-input-and-output)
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
| **1. User Input** | Reads a positive monthly budget and repeats expense entry (`amount`, `category`, `description`) using a `while` loop until the user stops (`n`). |
| **2. Expense Storage (Lists)** | Stores each expense in three parallel lists (`amounts`, `categories`, `descriptions`), linked by index. |
| **3. Calculations** | Uses `for` loops and basic arithmetic to compute total expenditure, remaining budget, average expense, highest expense, and category-wise totals. |
| **4. Budget Check** | Uses `if-elif-else` to compare `total` against `budget`. |
| **5. Summary Output** | Prints all expenses, category-wise totals, final summary figures, and the budget status message. |

---

## Python Concepts Used

| Concept | Where It Is Used in `main.py` |
|---|---|
| **`input()` and `print()`** | Reads user input and displays results. |
| **Variables** | Stores `budget`, `total`, `remaining`, `average`, highest expense details, and loop controls. |
| **Parallel Lists** | `amounts`, `categories`, and `descriptions` store expense records; `category_names` and `category_totals` store category totals. |
| **`while` loop** | Validates positive numbers (`budget`, `amount`) and repeats expense entry until the user stops. |
| **`for` loop** | Sums amounts, finds the highest expense, groups categories, and prints lists. |
| **`if-elif-else`** | Checks whether a category already exists and prints the budget status message. |
| **Arithmetic operators** | `+` (total), `-` (remaining budget and excess), `/` (average). |

No external libraries, functions, classes, databases, or web frameworks are used.

---

## Algorithm Overview

1. Read and validate the monthly budget (`> 0`).
2. Create empty parallel lists for amounts, categories, and descriptions.
3. Repeat in a `while` loop while the user answers `y` or `Y`: read a valid amount (`> 0`), category, and description, and append each to its list.
4. Calculate `total` using a `for` loop, then compute `remaining` (`budget - total`) and `average` (`total / len(amounts)`).
5. Scan `amounts` with a `for` loop to find the highest expense.
6. Group expenses by category into `category_names` and `category_totals`.
7. Display all expenses, category-wise totals, the final summary, and the budget status message.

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
| Complete interactive program | `O(n + r + n × k)` | Depends on `n` expenses entered and `r` invalid-input retries (`<= 0`). |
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
3. If you enter `0` or a negative number, the program prints `Budget must be more than 0.` and asks again.

### Enter Each Expense

1. **Enter expense amount:** Type a positive number (e.g., `1200` or `50.5`) and press **Enter**. Values `<= 0` are rejected and re-asked.
2. **Enter expense category:** Type a category name such as `Food`, `Rent`, `Travel`, or `Books`. Use the same spelling and capitalization each time so matching expenses combine properly (categories are case-sensitive).
3. **Enter short description:** Type a brief note (e.g., `Mess bill`) and press **Enter**.
4. **Add another expense? (y/n):** Type `y` (or `Y`) to add another expense, or `n` to stop and view the summary.

### View the Summary

Right after typing `n` and pressing **Enter**, the program prints:

1. **All Expenses** — numbered list of all entered items.
2. **Category-wise Expenses** — total spending per category.
3. **Final Expense Summary** — monthly budget, total expenditure, remaining budget, average expense, and highest expense.
4. **Budget Message** — warning if over budget, note if exact budget is used, or positive message if within budget.

---

## Sample Input and Output

### Sample Input

Enter these lines one by one, pressing **Enter** after each line:

```text
5000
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
Enter your monthly budget: 5000
Enter expense amount: 2000
Enter expense category: Rent
Enter short description: Room rent
Add another expense? (y/n): y
Enter expense amount: 1200
Enter expense category: Food
Enter short description: Mess bill
Add another expense? (y/n): y
Enter expense amount: 800
Enter expense category: Travel
Enter short description: Bus pass
Add another expense? (y/n): y
Enter expense amount: 500
Enter expense category: Food
Enter short description: Snacks
Add another expense? (y/n): y
Enter expense amount: 1000
Enter expense category: Books
Enter short description: Textbooks
Add another expense? (y/n): n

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
```

---

## Conclusion

The **Personal Expense Calculator** provides a clean, beginner-friendly way to record expenses, monitor a monthly budget, and practise fundamental Python concepts. Combined with the detailed flowchart and time/space complexity analysis in [algorithm.md](algorithm.md), the project explains not only what the program does, but also how it works, why the algorithm is suitable, and how efficiently it performs.
