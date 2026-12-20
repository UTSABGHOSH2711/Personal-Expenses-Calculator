# Algorithm: Personal Expense Calculator

1. Start the program.
2. Ask the user to enter the monthly budget.
3. If the budget is 0 or less, show a message and ask again until the budget is more than 0.
4. Make three empty lists: `amounts`, `categories`, and `descriptions`.
5. Set `more` to `"y"` so the loop can start.
6. Repeat these steps while `more` is `"y"` or `"Y"`:
   1. Ask the user to enter the expense amount.
   2. If the amount is 0 or less, show a message and ask again until the amount is more than 0.
   3. Ask the user to enter the expense category.
   4. Ask the user to enter a short description.
   5. Save the amount in `amounts`, the category in `categories`, and the description in `descriptions`.
   6. Ask the user `Add another expense? (y/n):` and save the answer in `more`.
7. Set `total` to `0`. Use a `for` loop to add each value in `amounts` to `total`.
8. Calculate `remaining` budget: `budget - total`.
9. Calculate `average` expense: `total / len(amounts)`.
10. Find the highest expense:
    1. Start with the first expense (`amounts[0]`, `categories[0]`, `descriptions[0]`) as the highest.
    2. Use a `for` loop to check every expense in `amounts`.
    3. If an amount is bigger than `highest_amount`, update `highest_amount`, `highest_category`, and `highest_description`.
11. Calculate category-wise expenses:
    1. Make two empty lists: `category_names` and `category_totals`.
    2. Use a `for` loop to check each expense.
    3. If the category is already in `category_names`, add the amount to its total in `category_totals`.
    4. If the category is new, add the category to `category_names` and its amount to `category_totals`.
12. Use a `for` loop to display all entered expenses.
13. Use a `for` loop to display category-wise expenses.
14. Display the final expense summary (monthly budget, total expenditure, remaining budget, average expense, and highest expense).
15. Check the budget conditions:
    1. If `total > budget`, show a warning with the extra amount spent.
    2. Else if `total == budget`, show a note that the full budget was used.
    3. Else, show a message that the user is within the budget.
16. End the program.
