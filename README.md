# Personal Expense Calculator

## 1. What is this project?

This is a simple Python program called **Personal Expense Calculator**. It helps you write down your expenses for one month. It adds up your spending and checks if you stayed inside your budget.

---

## 2. Why did we make it?

- To keep a simple record of monthly spending.
- To see how much money is spent in each category.
- To know when spending goes over the budget.
- To practise basic Python as a beginner.

---

## 3. What does the program do?

The program asks for your monthly budget first. Then it asks for your expenses one by one. When you are done, it shows all your expenses, adds them up, and tells you how much budget is left.

---

## 4. Features

1. Takes your monthly budget.
2. Takes each expense amount.
3. Takes a category for each expense (like `Food`, `Rent`, `Travel`).
4. Takes a short description for each expense.
5. Lets you enter many expenses one after another.
6. Calculates the total money spent.
7. Calculates the remaining budget.
8. Shows total spending for each category.
9. Finds the highest single expense.
10. Calculates the average expense.
11. Shows a warning if you spend more than your budget.
12. Shows the final expense summary at the end.

---

## 5. Python Concepts Used

- `input()` — to take values from the user.
- `print()` — to show messages and results on the screen.
- **Variables** — to save values like `budget`, `total`, and `average`.
- **Lists** — to save many expense amounts, categories, and descriptions.
- **`while` loop** — to ask again for invalid numbers and to enter many expenses.
- **`for` loop** — to calculate the total, find the highest expense, group categories, and print lists.
- **`if-elif-else`** — to check conditions like whether the budget is exceeded.
- **Basic math** — `+` to add, `-` to subtract, and `/` to divide.

---

## 6. Project Structure

```text
Personal-Expenses-Calculator/
│
├── main.py
├── README.md
├── algorithm.md
└── .gitignore
```

- `main.py` — the Python program you run.
- `README.md` — this guide.
- `algorithm.md` — the step-by-step plan of the program.
- `.gitignore` — tells Git to skip extra files made by Python.

---

## 7. How to Install Python

1. Open your web browser.
2. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/).
3. Click the **Download Python** button.
4. Open the downloaded file.
5. On Windows, tick the box **Add python.exe to PATH** at the bottom.
6. Click **Install Now** and wait until it finishes.
7. Click **Close**.

---

## 8. How to Open the Project

1. Download or copy the `Personal-Expenses-Calculator` folder to your computer.
2. Open **VS Code**.
3. Click **File** at the top left.
4. Click **Open Folder...**.
5. Select the `Personal-Expenses-Calculator` folder.
6. Click **Select Folder**.

You can also open the folder in File Explorer (Windows) or Finder (Mac).

---

## 9. How to Open the Terminal

**In VS Code:**

1. Click **Terminal** in the top menu.
2. Click **New Terminal**.
3. A text box opens at the bottom of the screen.

**Without VS Code:**

- **Windows:** Press the Windows key, type `cmd`, and press **Enter**. Then go to the project folder using `cd path\to\Personal-Expenses-Calculator`.
- **Mac / Linux:** Open the **Terminal** app. Then go to the project folder using `cd path/to/Personal-Expenses-Calculator`.

---

## 10. How to Run `main.py`

1. In the terminal, type:

   ```text
   python main.py
   ```

2. Press **Enter**.
3. If `python` does not work on Mac or Linux, type:

   ```text
   python3 main.py
   ```

4. Press **Enter**.

The program will now start and ask you questions.

---

## 11. How to Enter the Monthly Budget

1. The screen shows:

   ```text
   Enter your monthly budget:
   ```

2. Type a number only. Do not type `Rs.`, `$`, or commas. For example, type `5000`.
3. Press **Enter**.
4. If you type `0` or a negative number (like `-100`), the program says:

   ```text
   Budget must be more than 0.
   ```

   Then it asks you again until you type a number bigger than `0`.

---

## 12. How to Enter Expenses

After the budget, the program asks for one expense at a time:

1. **Enter expense amount:**
   - Type a number only (for example, `1200` or `50.5`).
   - Press **Enter**.
   - If you type `0` or a negative number, the program says `Amount must be more than 0.` and asks again.
2. **Enter expense category:**
   - Type a short word like `Food`, `Rent`, `Travel`, or `Books`.
   - Press **Enter**.
   - Use the same spelling and capital letter each time (for example, always `Food`, not `food`). Then they are added together.
3. **Enter short description:**
   - Type a few words about the expense (for example, `Mess bill`).
   - Press **Enter**.
4. **Add another expense? (y/n):**
   - Type `y` (or `Y`) and press **Enter** to add one more expense.
   - Type `n` and press **Enter** when you are finished.

---

## 13. How to View the Summary

Right after you type `n` and press **Enter**, the program prints the results on the screen:

1. **All Expenses:** every expense you entered, with its number, description, category, and amount.
2. **Category-wise Expenses:** the total amount spent in each category.
3. **Final Expense Summary:** your monthly budget, total expenditure, remaining budget, average expense, and highest expense.
4. **Budget Message:**
   - If you spent more than your budget, it shows a **Warning** with the extra amount.
   - If you spent the exact budget, it says you used your full budget.
   - If you spent less than your budget, it says you are within your budget.

---

## 14. Complete Sample Input

Type these values one by one when the program asks. Press **Enter** after each line.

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

What these values mean:

| Item | Amount | Category | Description |
|------|--------|----------|-------------|
| Monthly Budget | 5000 | — | — |
| Expense 1 | 2000 | Rent | Room rent |
| Expense 2 | 1200 | Food | Mess bill |
| Expense 3 | 800 | Travel | Bus pass |
| Expense 4 | 500 | Food | Snacks |
| Expense 5 | 1000 | Books | Textbooks |

---

## 15. Complete Sample Output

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

## 16. Conclusion

This project is a simple and useful way to track monthly spending with Python. It uses only basic ideas like `input()`, `print()`, variables, lists, loops, `if-else`, and simple math. A beginner can read the code easily, run it in a few seconds, and understand every line.
