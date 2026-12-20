# Personal Expense Calculator

A simple, beginner-friendly command-line program written in **Python** that helps users record their daily expenses, calculate their spending and check whether their monthly budget is being followed.

---

## Table of Contents

1. [Problem Statement](#problem-statement)
2. [Project Objectives](#project-objectives)
3. [Features](#features)
4. [Python Concepts Used](#python-concepts-used)
5. [Python Source Code](#python-source-code)
6. [Sample Input](#sample-input)
7. [Sample Output](#sample-output)
8. [How to Run the Program](#how-to-run-the-program)
9. [Conclusion](#conclusion)

---

## Problem Statement

Many students and working people find it difficult to keep track of where their money goes every month. Without a record of expenses, it is easy to overspend and go beyond the planned budget.

The aim of this project is to develop a program that helps users **record expenses**, **calculate spending** and **check whether their monthly budget is being followed**.

---

## Project Objectives

- To accept a monthly budget from the user.
- To record multiple expenses with amount, category and description.
- To calculate the total expenditure and the remaining budget.
- To show how much money is spent in each category.
- To find the highest expense and the average expense.
- To warn the user when spending goes beyond the budget.
- To practise basic Python concepts such as lists, loops and conditions.

---

## Features

| No. | Feature | Description |
|:---:|---------|-------------|
| 1 | Monthly Budget | Accepts the monthly budget amount from the user. |
| 2 | Expense Entry | Accepts the expense amount, category and a short description. |
| 3 | Multiple Expenses | Allows the user to keep entering expenses until they choose to stop. |
| 4 | Total Expenditure | Calculates the total of all expenses. |
| 5 | Remaining Budget | Calculates the budget left after all expenses. |
| 6 | Category-wise Display | Shows the total amount spent in each category. |
| 7 | Highest Expense | Finds the single largest expense. |
| 8 | Average Expense | Calculates the average amount per expense. |
| 9 | Budget Warning | Displays a warning when expenditure exceeds the budget. |
| 10 | Complete Summary | Shows all expenses entered during the session. |

---

## Python Concepts Used

| Concept | Where it is used |
|---------|------------------|
| **Variables** | To store the budget, total, remaining budget, average, etc. |
| **input() and print()** | To take data from the user and display results. |
| **Lists** | `amounts`, `categories` and `descriptions` store all expense records. `category_names` and `category_totals` store category-wise totals. |
| **while loop** | To enter expenses repeatedly until the user types `n`, and to re-ask for a valid budget. |
| **for loop** | To calculate the total, find the highest expense, group expenses by category and print the summary. |
| **if-elif-else** | To check for invalid amounts, check whether a category already exists and decide the budget status. |
| **Arithmetic operators** | `+` for total, `-` for remaining budget, `/` for average. |

> **Note:** The three lists `amounts`, `categories` and `descriptions` work together. The values at the same position (index) in each list belong to the same expense. For example, `amounts[0]`, `categories[0]` and `descriptions[0]` together describe the first expense.

---

## Python Source Code

Save the following code in a file named `expense_calculator.py`.

```python
print("=" * 50)
print("          PERSONAL EXPENSE CALCULATOR")
print("=" * 50)

budget = float(input("Enter your monthly budget (Rs.): "))

while budget <= 0:
    print("Budget must be greater than zero. Please try again.")
    budget = float(input("Enter your monthly budget (Rs.): "))

amounts = []
categories = []
descriptions = []

choice = "y"

while choice == "y" or choice == "Y":
    print()
    print("--- Expense", len(amounts) + 1, "---")
    amount = float(input("Enter expense amount (Rs.): "))

    if amount <= 0:
        print("Amount must be greater than zero. This expense is not added.")
    else:
        category = input("Enter category (Food, Rent, Travel, etc.): ")
        description = input("Enter a short description: ")

        category = category.strip().title()

        amounts.append(amount)
        categories.append(category)
        descriptions.append(description)
        print("Expense added successfully.")

    choice = input("Do you want to add another expense? (y/n): ")

print()
print("=" * 50)
print("                EXPENSE SUMMARY")
print("=" * 50)

if len(amounts) == 0:
    print("No expenses were entered.")
    print(f"Monthly Budget    : Rs. {budget:.2f}")
    print(f"Remaining Budget  : Rs. {budget:.2f}")
else:
    print("All Expenses:")
    for i in range(len(amounts)):
        print(f"{i + 1}. {descriptions[i]} | {categories[i]} | Rs. {amounts[i]:.2f}")

    total = 0
    for amount in amounts:
        total = total + amount

    remaining = budget - total

    highest_index = 0
    for i in range(len(amounts)):
        if amounts[i] > amounts[highest_index]:
            highest_index = i

    average = total / len(amounts)

    category_names = []
    category_totals = []
    for i in range(len(amounts)):
        if categories[i] in category_names:
            position = category_names.index(categories[i])
            category_totals[position] = category_totals[position] + amounts[i]
        else:
            category_names.append(categories[i])
            category_totals.append(amounts[i])

    print()
    print("Category-wise Expenses:")
    for i in range(len(category_names)):
        print(f"{category_names[i]} : Rs. {category_totals[i]:.2f}")

    print()
    print(f"Monthly Budget    : Rs. {budget:.2f}")
    print(f"Total Expenditure : Rs. {total:.2f}")
    print(f"Remaining Budget  : Rs. {remaining:.2f}")
    print(f"Number of Expenses: {len(amounts)}")
    print(f"Average Expense   : Rs. {average:.2f}")
    print(f"Highest Expense   : Rs. {amounts[highest_index]:.2f} ({descriptions[highest_index]})")

    print()
    if total > budget:
        print(f"WARNING: You have exceeded your budget by Rs. {total - budget:.2f}!")
    elif total == budget:
        print("NOTE: You have used your entire budget.")
    else:
        print("Good job! You are within your budget.")

print("=" * 50)
print("Thank you for using the Personal Expense Calculator!")
```

### How the Program Works

1. **Budget input:** The user enters the monthly budget. A `while` loop makes sure the budget is greater than zero.
2. **Expense entry:** Inside a `while` loop, the user enters the amount, category and description of each expense. Each value is added to its own list using `append()`. The loop continues as long as the user types `y`.
3. **Total:** A `for` loop adds every amount to the variable `total`.
4. **Remaining budget:** `remaining = budget - total`. A negative value means the budget has been exceeded.
5. **Highest expense:** A `for` loop compares each amount and remembers the position of the largest one.
6. **Average:** `average = total / number of expenses`.
7. **Category-wise totals:** For each expense, if its category is already in `category_names`, its amount is added to that category's total. Otherwise, the new category is added to the list.
8. **Budget status:** An `if-elif-else` block prints a warning if the budget is exceeded, a note if it is fully used, or a message saying the user is within budget.

---

## Sample Input

The following values are entered one by one when the program asks for them:

```
8000
4000
Rent
Hostel room rent
y
1500
Food
Mess bill
y
600
Travel
Monthly bus pass
y
450
food
Snacks and tea
y
1200
Books
Engineering textbooks
y
800
Entertainment
Movie with friends
n
```

| Field | Value |
|-------|-------|
| Monthly Budget | Rs. 8000 |
| Expense 1 | 4000 - Rent - Hostel room rent |
| Expense 2 | 1500 - Food - Mess bill |
| Expense 3 | 600 - Travel - Monthly bus pass |
| Expense 4 | 450 - food - Snacks and tea |
| Expense 5 | 1200 - Books - Engineering textbooks |
| Expense 6 | 800 - Entertainment - Movie with friends |

> **Note:** Expense 4 is entered with the category `food` in lowercase. The program converts it to `Food`, so it is added to the same category as Expense 2.

---

## Sample Output

```
==================================================
          PERSONAL EXPENSE CALCULATOR
==================================================
Enter your monthly budget (Rs.): 8000

--- Expense 1 ---
Enter expense amount (Rs.): 4000
Enter category (Food, Rent, Travel, etc.): Rent
Enter a short description: Hostel room rent
Expense added successfully.
Do you want to add another expense? (y/n): y

--- Expense 2 ---
Enter expense amount (Rs.): 1500
Enter category (Food, Rent, Travel, etc.): Food
Enter a short description: Mess bill
Expense added successfully.
Do you want to add another expense? (y/n): y

--- Expense 3 ---
Enter expense amount (Rs.): 600
Enter category (Food, Rent, Travel, etc.): Travel
Enter a short description: Monthly bus pass
Expense added successfully.
Do you want to add another expense? (y/n): y

--- Expense 4 ---
Enter expense amount (Rs.): 450
Enter category (Food, Rent, Travel, etc.): food
Enter a short description: Snacks and tea
Expense added successfully.
Do you want to add another expense? (y/n): y

--- Expense 5 ---
Enter expense amount (Rs.): 1200
Enter category (Food, Rent, Travel, etc.): Books
Enter a short description: Engineering textbooks
Expense added successfully.
Do you want to add another expense? (y/n): y

--- Expense 6 ---
Enter expense amount (Rs.): 800
Enter category (Food, Rent, Travel, etc.): Entertainment
Enter a short description: Movie with friends
Expense added successfully.
Do you want to add another expense? (y/n): n

==================================================
                EXPENSE SUMMARY
==================================================
All Expenses:
1. Hostel room rent | Rent | Rs. 4000.00
2. Mess bill | Food | Rs. 1500.00
3. Monthly bus pass | Travel | Rs. 600.00
4. Snacks and tea | Food | Rs. 450.00
5. Engineering textbooks | Books | Rs. 1200.00
6. Movie with friends | Entertainment | Rs. 800.00

Category-wise Expenses:
Rent : Rs. 4000.00
Food : Rs. 1950.00
Travel : Rs. 600.00
Books : Rs. 1200.00
Entertainment : Rs. 800.00

Monthly Budget    : Rs. 8000.00
Total Expenditure : Rs. 8550.00
Remaining Budget  : Rs. -550.00
Number of Expenses: 6
Average Expense   : Rs. 1425.00
Highest Expense   : Rs. 4000.00 (Hostel room rent)

WARNING: You have exceeded your budget by Rs. 550.00!
==================================================
Thank you for using the Personal Expense Calculator!
```

### Verification of Calculations

| Calculation | Working | Result |
|-------------|---------|--------|
| Total Expenditure | 4000 + 1500 + 600 + 450 + 1200 + 800 | **Rs. 8550.00** |
| Remaining Budget | 8000 - 8550 | **Rs. -550.00** |
| Average Expense | 8550 / 6 | **Rs. 1425.00** |
| Highest Expense | Largest of all six amounts | **Rs. 4000.00** |
| Food Category | 1500 + 450 | **Rs. 1950.00** |
| Budget Exceeded By | 8550 - 8000 | **Rs. 550.00** |

---

## How to Run the Program

### Requirements

- **Python 3.6 or higher** (download from [python.org](https://www.python.org/downloads/))
- No external libraries are needed.

### Steps

1. Copy the code from the [Python Source Code](#python-source-code) section.
2. Paste it into a new file and save it as `expense_calculator.py`.
3. Open a terminal (Command Prompt on Windows, Terminal on macOS/Linux).
4. Go to the folder where the file is saved:

   ```bash
   cd path/to/your/folder
   ```

5. Run the program:

   ```bash
   python expense_calculator.py
   ```

   On some macOS/Linux systems, use `python3` instead:

   ```bash
   python3 expense_calculator.py
   ```

6. Enter the budget and expenses when asked. Type `y` to add another expense or `n` to finish and see the summary.

> **Note:** Enter only numbers (for example `1500` or `250.50`) for the budget and expense amounts.

---

## Conclusion

The **Personal Expense Calculator** is a simple and practical Python program that helps users keep track of their spending. It records multiple expenses, calculates the total and remaining budget, shows category-wise spending, finds the highest and average expense, and warns the user when the budget is exceeded.

This project shows how basic Python concepts such as **variables, lists, loops, conditions and arithmetic operators** can be used together to solve a real-life problem. It is a good starting project for beginners to understand how to store, process and display data in Python.
