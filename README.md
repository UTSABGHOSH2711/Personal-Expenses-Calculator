# Personal Expense Calculator

## Introduction

This is a small Python program. It helps you keep track of your expenses for one month.

## Problem Statement

It can be hard to remember how much money you spend. You may also spend more than your budget.

## What We Do

The program asks for your budget. Then it lets you enter each expense. At the end, it shows how much you spent.

## Why We Do It

We use this program to practise Python and to keep a simple record of spending.

## How the Program Works

1. Enter a budget greater than zero.
2. Enter an expense amount, a category, and a short description.
3. Type `y` to add another expense. Type `n` when you are done.
4. The program shows your expenses and a summary.

The program changes category names to start with a capital letter. For example, `food` becomes `Food`.

## Features

- Saves more than one expense while the program is running.
- Shows the total and average expense.
- Adds expenses with the same category together.
- Shows the largest expense.
- Shows the money left in the budget.
- Tells you if you are over, at, or under your budget.
- Does not add an expense if its amount is zero or less.

## Python Concepts Used

- `input()` asks you to enter information.
- `print()` shows words and numbers.
- Variables keep values, such as the budget.
- Lists keep expense amounts, categories, and descriptions.
- Loops let the program repeat steps.
- `if` statements let the program choose what to do.
- Math adds and compares amounts.

## How to Run the Program

You need Python 3.6 or newer. You do not need to install extra packages.

1. Open a terminal in this folder.
2. Run:

   ```text
   python main.py
   ```

   If that does not work, try `python3 main.py`.
3. Enter numbers when the program asks for money. Enter a number greater than zero for the budget.

## Sample Input and Output

This example uses a budget of Rs. 1000 and two expenses.

```text
==================================================
          PERSONAL EXPENSE CALCULATOR
==================================================
Enter your monthly budget (Rs.): 1000

--- Expense 1 ---
Enter expense amount (Rs.): 600
Enter category (Food, Rent, Travel, etc.): Food
Enter a short description: Groceries
Expense added successfully.
Do you want to add another expense? (y/n): y

--- Expense 2 ---
Enter expense amount (Rs.): 500
Enter category (Food, Rent, Travel, etc.): Travel
Enter a short description: Bus
Expense added successfully.
Do you want to add another expense? (y/n): n

==================================================
                EXPENSE SUMMARY
==================================================
All Expenses:
1. Groceries | Food | Rs. 600.00
2. Bus | Travel | Rs. 500.00

Category-wise Expenses:
Food : Rs. 600.00
Travel : Rs. 500.00

Monthly Budget    : Rs. 1000.00
Total Expenditure : Rs. 1100.00
Remaining Budget  : Rs. -100.00
Number of Expenses: 2
Average Expense   : Rs. 550.00
Highest Expense   : Rs. 600.00 (Groceries)

WARNING: You have exceeded your budget by Rs. 100.00!
==================================================
Thank you for using the Personal Expense Calculator!
```
## Conclusion

This program helps you see where your money goes. It is also a simple way to learn about Python input, lists, loops, conditions, and math.
