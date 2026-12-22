# Algorithm and Complexity Analysis: Personal Expense Calculator

## 1. Problem Definition

Many students and individuals struggle to track their monthly spending. Without a clear record, it is easy to lose track of where money goes and exceed a planned budget.

The **Personal Expense Calculator** solves this problem by recording a monthly budget and multiple expenses, calculating spending statistics (total, remaining budget, average, highest expense, and category-wise totals), and warning the user if spending goes beyond the budget.

---

## 2. Objective

- Accept a valid monthly budget greater than zero.
- Record multiple expenses with amount, category, and short description.
- Calculate total expenditure, remaining budget, and average expense.
- Identify the highest individual expense along with its description and category.
- Group and sum expenses by category.
- Check whether total spending is over, equal to, or within the monthly budget.
- Display a clear final summary using only basic Python concepts (variables, lists, loops, conditions, and arithmetic).
- Analyse how efficiently the algorithm performs using **time complexity** and **space complexity**.

---

## 3. Input and Output

### Inputs

| Input | Type | Validation | Description |
|---|---|---|---|
| Monthly budget | `float` | Must be numeric and `> 0` (`try / except ValueError / else`) | Planned spending limit for the month. |
| Expense amount | `float` | Must be numeric and `> 0` (`try / except ValueError / else`) | Cost of one expense item. |
| Expense category | `str` | Trimmed; defaults to `"General"` if empty (case-sensitive) | Group name such as `Food`, `Rent`, `Travel`, or `Books`. |
| Short description | `str` | Trimmed; defaults to `"No description"` if empty | Brief note about the expense (e.g., `Mess bill`). |
| Continue choice (`choice`) | `str` | Validated by `ask_yes_no()` (`"y"` or `"n"`, case-insensitive) | Controls whether expenses are added. |

### Outputs

| Output | Description |
|---|---|
| Status / Error Messages | Budget acceptance, `ValueError` retry prompts, `ZeroDivisionError` notice, `KeyboardInterrupt` safe exit message, `finally` completion/goodbye messages. |
| All Expenses | Numbered list of every expense (or `"No expenses were recorded."` if `0` expenses). |
| Category-wise Expenses | Total spent in each unique category (or `"No categories to display."` if empty). |
| Final Expense Summary | Monthly budget, total expenditure, remaining budget, average expense (`0.0` if `0` expenses), and highest expense (`"None"` if `0` expenses). |
| Budget Status Message | Warning if `total > budget`, note if `total == budget`, or positive message if `total < budget`. |

---

## 4. Variables and Data Structures

The program in `main.py` uses simple variables and **parallel lists** (separate lists where items at the same position/index belong to the same record).

| Name | Type | Purpose in `main.py` |
|---|---|---|
| `budget` | `float` | Stores the user's monthly budget. |
| `choice` | `str` | Controls the expense-entry `while` loop (`"y"` continues, `"n"` stops via `ask_yes_no()`). |
| `amount` | `float` | Temporarily holds the current expense amount during input and validation. |
| `category` | `str` | Temporarily holds the current expense category during input. |
| `description` | `str` | Temporarily holds the current expense description during input. |
| `amounts` | `list[float]` | Stores all entered expense amounts in order. |
| `categories` | `list[str]` | Stores the category of each expense at the matching index. |
| `descriptions` | `list[str]` | Stores the description of each expense at the matching index. |
| `total` | `float` | Accumulates the sum of all values in `amounts`. |
| `remaining` | `float` | Stores `budget - total` (negative when over budget). |
| `average` | `float` | Stores `total / len(amounts)`. |
| `highest_amount` | `float` | Stores the largest expense amount found so far. |
| `highest_category` | `str` | Stores the category of the largest expense. |
| `highest_description` | `str` | Stores the description of the largest expense. |
| `category_names` | `list[str]` | Stores each unique category name found in `categories`. |
| `category_totals` | `list[float]` | Stores the running total for each unique category at the matching index. |
| `pos` | `int` | Stores the index of an existing category inside `category_names`. |
| `summary` | `dict` | Stores calculated results returned by `calculate_summary()` for `display_report()`. |

### Modular Functions

| Function | Parameters | Returns | Responsibility |
|---|---|---|---|
| `get_monthly_budget()` | None | `float` | Reads and validates positive budget (`try / except ValueError / else`). |
| `ask_yes_no(prompt)` | `prompt` | `str` | Validates `"y"` or `"n"` input (case-insensitive). |
| `add_expense(amounts, categories, descriptions)` | 3 lists | None | Validates amount (`try / except ValueError / else`) and appends one expense record. |
| `get_category_totals(amounts, categories)` | 2 lists | `(list, list)` | Groups expenses into parallel lists `category_names` and `category_totals`. |
| `calculate_summary(budget, amounts, categories, descriptions)` | `budget`, 3 lists | `dict` | Computes `total`, `remaining`, `average` (`try / except ZeroDivisionError / else / finally`), highest expense, and category totals. |
| `display_report(budget, amounts, categories, descriptions, summary)` | `budget`, 3 lists, `summary` | None | Prints all expenses, category totals, final summary, and budget status. |
| `main()` | None | None | Runs the session inside `try / except KeyboardInterrupt / else / finally`. |

> **How parallel lists work:** For any index `i`, the values `amounts[i]`, `categories[i]`, and `descriptions[i]` describe the same expense. Similarly, `category_names[j]` and `category_totals[j]` store one category and its total.

---

## 5. Algorithm Steps

1. Start `main()` inside a `try / except KeyboardInterrupt / else / finally` block.
2. Print `"Personal Expense Calculator"`.
3. Call `get_monthly_budget()`:
   1. Read input and convert to `float` inside `try`.
   2. If `budget <= 0`, raise `ValueError("Budget must be greater than 0.")`.
   3. On `ValueError`, print an error message and repeat.
   4. In `else`, confirm the budget and return it.
4. Create three empty parallel lists: `amounts`, `categories`, and `descriptions`.
5. Call `choice = ask_yes_no("Do you want to add an expense? (y/n): ")`.
6. While `choice == "y"`:
   1. Call `add_expense(amounts, categories, descriptions)`:
      1. Read `amount` inside `try` and raise `ValueError` if `amount <= 0`; on `ValueError`, print an error and repeat.
      2. In `else`, read `category` (default `"General"`), `description` (default `"No description"`), append to the three lists, and print `"Expense added successfully."`.
   2. Call `choice = ask_yes_no("Add another expense? (y/n): ")`.
7. Call `calculate_summary(budget, amounts, categories, descriptions)`:
   1. Set `total = 0.0` and sum all values in `amounts` using a `for` loop.
   2. Calculate `remaining = budget - total`.
   3. Inside `try`, calculate `average = total / len(amounts)`.
   4. On `ZeroDivisionError` (when `0` expenses exist), print a notice and set `average = 0.0`, `highest_amount = 0.0`, `highest_category = "None"`, `highest_description = "None"`.
   5. In `else` (when `len(amounts) > 0`), scan `amounts` with a `for` loop to find `highest_amount`, `highest_category`, and `highest_description`.
   6. In `finally`, print `"Summary calculation completed."`.
   7. Call `get_category_totals(amounts, categories)` to build `category_names` and `category_totals` using parallel lists.
   8. Return all results as a `summary` dictionary.
8. Call `display_report(budget, amounts, categories, descriptions, summary)`:
   1. Print all entered expenses (or `"No expenses were recorded."`).
   2. Print category-wise totals (or `"No categories to display."`).
   3. Print the final expense summary (`Highest Expense: None` if empty).
   4. Compare `total` with `budget` (`if / elif / else`) and print the appropriate warning, note, or positive message.
9. If `KeyboardInterrupt` occurs at any point, print `"Program interrupted by user (Ctrl+C). Exiting safely..."`.
10. In `main()`'s `else` block (no interrupt), print `"Session completed successfully."`.
11. In `main()`'s `finally` block (always executed), print `"Thank you for using Personal Expense Calculator. Goodbye!"`.
12. End the program.

---

## 6. Algorithm Flow

```text
Start (main() try block)
  │
  ▼
get_monthly_budget() ── ValueError (text or <= 0) ──► Print error & retry
  │
  ▼ (valid budget > 0)
Create empty lists: amounts, categories, descriptions
choice = ask_yes_no("Do you want to add an expense? (y/n): ")
  │
  ▼
┌─► While choice == "y":
│     add_expense():
│       Read amount ── ValueError (text or <= 0) ──► Print error & retry
│       Read category (default "General"), description (default "No description")
│       Append to amounts, categories, descriptions
│     choice = ask_yes_no("Add another expense? (y/n): ")
└─────┘ (choice == "n")
  │
  ▼
calculate_summary():
  Calculate total (for loop) & remaining = budget - total
  try: average = total / len(amounts)
    ├── ZeroDivisionError (n == 0) ──► Print notice, average=0.0, highest="None"
    └── else (n > 0)               ──► Scan amounts for highest expense
  finally: Print "Summary calculation completed."
  get_category_totals() (parallel lists)
  │
  ▼
display_report():
  Print All Expenses (or empty message)
  Print Category-wise Expenses (or empty message)
  Print Final Expense Summary
  Compare total with budget (if / elif / else)
  │
  ├── (KeyboardInterrupt at any input) ──► Print safe Ctrl+C exit message
  └── (else: no interrupt)             ──► Print "Session completed successfully."
  │
  ▼
finally: Print "Thank you for using Personal Expense Calculator. Goodbye!"
  │
  ▼
End
```

**Flow summary:** `User Input → Expense Storage (Lists) → Calculations → Budget Check → Summary Output`

---

## 7. Time Complexity Analysis

### 7.1 What Is Time Complexity?

**Time complexity** describes how the amount of work (number of steps) performed by an algorithm grows as the input size increases. It does **not** measure exact seconds on a clock, because execution time depends on hardware speed and operating system load.

Computer scientists express time complexity using **Big-O notation**, written as `O(...)`. Big-O focuses on the dominant growth rate when inputs become large.

In our project:

- **`n`** represents the **number of expenses** entered by the user (so `len(amounts) == n`, with `n >= 0`; when `n = 0`, `calculate_summary()` catches `ZeroDivisionError` in `O(1)` time).
- **`k`** represents the **number of unique categories** entered by the user (with `0 <= k <= n`).

**How efficiency changes as `n` grows:**

| Expenses (`n`) | Steps for a single `O(n)` loop | Steps for `O(n²)` (worst case) |
|---|---|---|
| `n = 5` | ~5 steps | ~25 steps |
| `n = 100` | ~100 steps | ~10,000 steps |
| `n = 10,000` | ~10,000 steps | ~100,000,000 steps |

### 7.2 Complexity of Individual Operations

The table below analyses the **actual operations in `main.py`**.

| Operation | Time Complexity | Reason |
|---|---|---|
| Validate budget (`while budget <= 0`) | `O(r_b)` | Runs once for valid input; repeats `r_b` times if the user enters invalid values (`<= 0`). |
| Add one expense (`append`) | `O(1)` amortized | Adds one value to the end of `amounts`, `categories`, and `descriptions`. |
| Enter all `n` expenses (`while` loop) | `O(n + r_a)` | Repeats `n` times for valid expenses, plus `r_a` retries for invalid amounts (`<= 0`). |
| Calculate total (`for value in amounts`) | `O(n)` | Visits every expense exactly once to add it to `total`. |
| Calculate remaining budget (`budget - total`) | `O(1)` | Performs a single subtraction. |
| Calculate average (`total / len(amounts)`) | `O(n)` overall (`O(1)` after `total`) | Computing the average from scratch must sum all `n` expenses (`O(n)`). Once `total` is known, the division itself is `O(1)` because Python stores list length. |
| Find highest expense (`for` loop) | `O(n)` | Visits and compares every expense once against `highest_amount`. |
| Category-wise calculation (`main.py` using two lists) | `O(n × k)` | For each of the `n` expenses, `in` and `.index()` scan `category_names` (size `k`). Behaves like `O(n)` when `k` is small, and `O(n²)` in the **worst case** when every expense has a different category (`k = n`). |
| Category-wise calculation (dictionary alternative) | `O(n)` average | If a Python dictionary (`dict`) were used instead of two lists, lookup and update would take `O(1)` **average case** time per expense. |
| Display all expenses (`for` loop) | `O(n)` | Prints every one of the `n` expense records. |
| Display category-wise expenses (`for` loop) | `O(k)` (at most `O(n)`) | Prints each unique category total once. |
| Budget check (`if / elif / else`) | `O(1)` | Performs at most two numeric comparisons. |

> **Key terminology:**
> - **Amortized `O(1)`:** Appending to a Python list takes 1 step almost every time. Occasionally, the list becomes full and Python allocates a larger array and copies items over. Averaged across many appends, the cost per append stays `O(1)`.
> - **Parallel lists vs Dictionary:** `main.py` intentionally uses **two parallel lists** (`category_names` and `category_totals`) so the program stays strictly within beginner-level Python concepts. Searching a list takes up to `O(k)` time per expense, giving **`O(n × k)`**. Using a Python **dictionary** (hash table) replaces linear search with direct **lookup** (`O(1)` average time), reducing category grouping to **`O(n)` average**.

### 7.3 Overall Time Complexity and Assumptions

It is important to separate the **summary calculation** from the **complete interactive program**:

| Scope | Time Complexity | Explanation |
|---|---|---|
| **Core summary operations** (total, average, highest, display) | `O(n)` | Each operation performs one linear pass over `amounts`. Constant factors drop in Big-O (e.g., `3n` simplifies to `O(n)`). |
| **Category-wise calculation (actual `main.py`)** | `O(n × k)` | Practically `O(n)` when `k` is a small constant (e.g., 4–10 everyday categories); `O(n²)` worst case when every expense has a unique category (`k = n`). |
| **Category-wise calculation (if using a dictionary)** | `O(n)` average | Assumes average `O(1)` hash-table lookup and update for category keys. |
| **Complete interactive program** | `O(n + r + n × k)` | Depends on user actions: `n` expenses entered, `r` invalid-input retries (`<= 0`), and the summary work above. Note: `main.py` uses a `y/n` entry loop, not a menu loop. |

**Assumptions behind these results:**
1. Basic arithmetic (`+`, `-`, `/`), comparisons (`>`, `==`, `<`), and variable assignments take `O(1)` time.
2. Python's `list.append()` takes `O(1)` amortized time and `len()` takes `O(1)` time.
3. Category names are short strings, so comparing two category names takes `O(1)` time for practical inputs.
4. For the dictionary comparison, hash-table lookup and update are assumed to be `O(1)` on average (worst-case hash collisions are rare in practice).
5. Interactive human typing time is excluded from algorithmic step counts.

---

## 8. Space Complexity Analysis

**Space complexity** measures how much extra computer memory (RAM) an algorithm needs as the input size `n` grows.

| Variables / Data Structures | Space Used | Reason |
|---|---|---|
| `amounts`, `categories`, `descriptions` | `O(n)` | Each list stores one entry per expense (`3n` list references total). |
| `category_names`, `category_totals` | `O(k)` (at most `O(n)`) | Each list stores one entry per unique category (`k <= n`). |
| `budget`, `choice`, `amount`, `category`, `description`, `total`, `remaining`, `average`, `highest_amount`, `highest_category`, `highest_description`, `pos`, `summary` dict shell, loop variables | `O(1)` | Fixed number of scalar variables regardless of `n`. |

**Overall Space Complexity:** `O(n) + O(k) + O(1)` = **`O(n)`** (since `k <= n`).

The program stores all entered expenses in memory during the session so it can display the full list and calculate every summary value at the end. (Replacing the two category lists with a dictionary would still store `k` category totals, so overall space complexity would remain **`O(n)`**.)

---

## 9. Complexity Comparison

| Complexity | Name | Simple Meaning | Example | Steps at `n = 10` | Steps at `n = 1,000` | Needed in Our Project? |
|---|---|---|---|---|---|---|
| `O(1)` | Constant | Same work regardless of `n`. | Accessing `amounts[0]`, subtracting `budget - total`. | `1` | `1` | Used for single math/check steps, but **cannot** compute total or highest expense. |
| `O(log n)` | Logarithmic | Cuts remaining work down each step. | Binary search in a sorted list or finding a word in a paper dictionary. | `~3` | `~10` | **No.** Skipping expenses would miss amounts and produce wrong totals/maximums. |
| `O(n)` | Linear | Work grows proportionally with `n`. | Summing all expenses, finding the highest expense, printing records. | `10` | `1,000` | **Yes.** Optimal for visiting every expense at least once. |
| `O(n log n)` | Linearithmic | Common in efficient **sorting**. | Sorting expenses from lowest to highest (`sort()`). | `~33` | `~10,000` | **No.** Sorting is unnecessary to sum, average, group, or find the maximum. |
| `O(n²)` | Quadratic | Work grows with `n × n` (often **nested loops**). | Comparing every expense with every other expense. | `100` | `1,000,000` | **No** for core calculations. Only list-based category search can reach `O(n²)` in the worst case (`k = n`). |

### Why Other Complexities Are Not Used for Core Calculations

- **Why not `O(1)`?** Because `main.py` accepts arbitrary expenses and computes the complete sum, average, highest expense, and full listing at summary time. Every expense must be examined at least once.
- **Why not `O(log n)`?** Logarithmic algorithms only work when you can discard large portions of input (like binary search on sorted data). Here, every single expense affects the total and maximum.
- **Why not `O(n log n)`?** Putting expenses in sorted order is extra work that none of the requirements ask for. Finding the maximum via sorting would be slower (`O(n log n)`) than a single scan (`O(n)`).
- **Why not `O(n²)`?** Nested comparisons between pairs of expenses are unnecessary for summing, averaging, or finding the largest value.

---

## 10. Why This Algorithm Is Suitable

1. **Optimal for core calculations (`O(n)`):** Any algorithm that computes the sum, average, maximum, and complete printout of `n` unsorted expenses must inspect all `n` items at least once. Therefore, `O(n)` is the best possible time complexity for these tasks.
2. **Readable sequential passes:** `main.py` uses separate `for` loops for summing, finding the highest expense, grouping categories, and printing. Performing a few separate `O(n)` passes is still **`O(n)`** overall (constant factors are ignored in Big-O), and it makes each step crystal clear for beginners.
3. **No unnecessary overhead:** The algorithm avoids sorting (`O(n log n)`) and unnecessary nested comparisons (`O(n²)`).
4. **Deliberate simplicity trade-off for categories:** Using two parallel lists (`category_names`, `category_totals`) avoids introducing dictionaries to a first-time Python learner. For typical monthly expense tracking where `k` (number of categories) is small (e.g., 4–10 categories), `O(n × k)` performs virtually like `O(n)`. When `k` could grow as large as `n`, switching to a dictionary is the natural upgrade to guarantee `O(n)` average time.

---

## 11. Conclusion

The **Personal Expense Calculator** uses a clean, modular, beginner-friendly algorithm built on functions, parallel lists, loops, conditions, basic arithmetic, and `try / except / else / finally` exception handling (`ValueError`, `ZeroDivisionError`, `KeyboardInterrupt`).

- **How it works:** Modular single-responsibility functions collect a validated budget and `n` expenses (`n >= 0`), store them in parallel lists, safely compute spending statistics and category totals, check the budget, and print a complete summary.
- **How efficiently it performs:** Core summary calculations run in **`O(n)`** time (`O(1)` when `n = 0`), list-based category grouping runs in **`O(n × k)`** time (`O(n)` when `k` is small, `O(n²)` worst case when `k = n`, or **`O(n)` average** if upgraded to a dictionary), and total memory usage is **`O(n)`**.
- **Why it is suitable:** Single-pass linear processing matches the problem's exact needs without wasting time on sorting or unnecessary complexity, making the program both reliable for interactive use and easy to explain during practical exams and vivas.
