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
| Monthly budget | `float` | Must be `> 0` (re-prompts until valid) | Planned spending limit for the month. |
| Expense amount | `float` | Must be `> 0` (re-prompts until valid) | Cost of one expense item. |
| Expense category | `str` | Any text (case-sensitive) | Group name such as `Food`, `Rent`, `Travel`, or `Books`. |
| Short description | `str` | Any text | Brief note about the expense (e.g., `Mess bill`). |
| Continue choice (`more`) | `str` | Loop continues while `"y"` or `"Y"` | Controls whether another expense is entered. |

### Outputs

| Output | Description |
|---|---|
| All Expenses | Numbered list of every expense showing description, category, and amount (rounded to 2 decimals). |
| Category-wise Expenses | Total amount spent in each unique category (rounded to 2 decimals). |
| Final Expense Summary | Monthly budget, total expenditure, remaining budget, average expense, and highest expense with its description and category. |
| Budget Status Message | Warning if `total > budget`, note if `total == budget`, or positive message if `total < budget`. |

---

## 4. Variables and Data Structures

The program in `main.py` uses simple variables and **parallel lists** (separate lists where items at the same position/index belong to the same record).

| Name | Type | Purpose in `main.py` |
|---|---|---|
| `budget` | `float` | Stores the user's monthly budget. |
| `more` | `str` | Controls the expense-entry `while` loop (`"y"`/`"Y"` continues, anything else stops). |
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

> **How parallel lists work:** For any index `i`, the values `amounts[i]`, `categories[i]`, and `descriptions[i]` describe the same expense. Similarly, `category_names[j]` and `category_totals[j]` store one category and its total.

---

## 5. Algorithm Steps

1. Start the program.
2. Ask the user to enter the monthly budget (`budget`).
3. While `budget <= 0`, print an error message and ask for `budget` again.
4. Create three empty lists: `amounts`, `categories`, and `descriptions`.
5. Set `more = "y"` so the expense-entry loop runs at least once.
6. Repeat while `more == "y"` or `more == "Y"`:
   1. Ask the user to enter the expense amount (`amount`).
   2. While `amount <= 0`, print an error message and ask for `amount` again.
   3. Ask the user to enter the expense category (`category`).
   4. Ask the user to enter a short description (`description`).
   5. Append `amount` to `amounts`, `category` to `categories`, and `description` to `descriptions`.
   6. Ask `Add another expense? (y/n):` and store the answer in `more`.
7. Set `total = 0`. Use a `for` loop over `amounts` to add every expense amount to `total`.
8. Calculate `remaining = budget - total`.
9. Calculate `average = total / len(amounts)`.
10. Find the highest expense:
    1. Initialize `highest_amount = amounts[0]`, `highest_category = categories[0]`, and `highest_description = descriptions[0]`.
    2. Loop through every index `i` from `0` to `len(amounts) - 1`.
    3. If `amounts[i] > highest_amount`, update `highest_amount`, `highest_category`, and `highest_description`.
11. Calculate category-wise expenses:
    1. Create two empty lists: `category_names` and `category_totals`.
    2. Loop through every index `i` from `0` to `len(amounts) - 1`.
    3. If `categories[i]` is already in `category_names`, find its position `pos` using `.index()` and add `amounts[i]` to `category_totals[pos]`.
    4. Else, append `categories[i]` to `category_names` and `amounts[i]` to `category_totals`.
12. Print all entered expenses using a `for` loop over `range(len(amounts))`.
13. Print category-wise totals using a `for` loop over `range(len(category_names))`.
14. Print the final expense summary: monthly budget, total expenditure, remaining budget, average expense, and highest expense (all rounded to 2 decimal places).
15. Check budget status:
    1. If `total > budget`, print a warning showing the excess amount `round(total - budget, 2)`.
    2. Else if `total == budget`, print a note that the full budget was used.
    3. Else, print a message saying the user is within the budget.
16. End the program.

---

## 6. Algorithm Flow

```text
Start
  │
  ▼
Read monthly budget
  │
  ├── budget <= 0 ──► Print error & read again
  │
  ▼ (budget > 0)
Create empty lists: amounts, categories, descriptions
Set more = "y"
  │
  ▼
┌─► While more == "y" or "Y":
│     Read amount (repeat if amount <= 0)
│     Read category, description
│     Append to amounts, categories, descriptions
│     Ask "Add another expense? (y/n):" -> more
└─────┘ (if no)
  │
  ▼
Calculate total (for loop over amounts)
Calculate remaining = budget - total
Calculate average = total / len(amounts)
Find highest expense (for loop over amounts)
Group category totals (for loop + category_names search)
  │
  ▼
Print All Expenses (for loop)
Print Category-wise Expenses (for loop)
Print Final Expense Summary
  │
  ▼
Compare total with budget:
  ├── total > budget  ──► Print Warning (over budget)
  ├── total == budget ──► Print Note (full budget used)
  └── total < budget  ──► Print "Within budget" message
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

- **`n`** represents the **number of expenses** entered by the user (so `len(amounts) == n`, with `n >= 1`).
- **`k`** represents the **number of unique categories** entered by the user (with `1 <= k <= n`).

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
| `budget`, `more`, `amount`, `category`, `description`, `total`, `remaining`, `average`, `highest_amount`, `highest_category`, `highest_description`, `pos`, loop variables | `O(1)` | Fixed number of scalar variables regardless of `n`. |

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

The **Personal Expense Calculator** uses a straightforward, beginner-friendly algorithm built on variables, parallel lists, loops, conditions, and basic arithmetic.

- **How it works:** It collects a validated budget and `n` expenses, stores them in parallel lists, computes spending statistics and category totals, checks the budget, and prints a complete summary.
- **How efficiently it performs:** Core summary calculations run in **`O(n)`** time, list-based category grouping runs in **`O(n × k)`** time (`O(n)` when `k` is small, `O(n²)` worst case when `k = n`, or **`O(n)` average** if upgraded to a dictionary), and total memory usage is **`O(n)`**.
- **Why it is suitable:** Single-pass linear processing matches the problem's exact needs without wasting time on sorting or unnecessary complexity, making the program both efficient for everyday use and easy to explain academically.
