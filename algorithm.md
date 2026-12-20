# Algorithm: Personal Expense Calculator

1. Start the program.
2. Show the program name.
3. Ask the user for a monthly budget.
4. If the budget is zero or less, show a message and ask again. Continue until the budget is greater than zero.
5. Make three empty lists: one for expense amounts, one for categories, and one for descriptions.
6. Set the answer to `y` so the first expense can be entered.
7. While the answer is `y` or `Y`, do these steps:
   1. Show the next expense number.
   2. Ask for the expense amount.
   3. If the amount is zero or less, show a message and do not save this expense.
   4. If the amount is greater than zero, ask for its category and a short description.
   5. Make the first letter of each category word a capital letter.
   6. Add the amount, category, and description to their own lists. The matching items in the lists belong to the same expense.
   7. Ask if the user wants to add another expense.
8. Show the expense summary title.
9. If the amount list is empty, say that no expenses were entered. Show the budget and show that the full budget is left. Then go to step 19.
10. If there is at least one expense, show each expense from the three lists. Do steps 11 to 18 only when there is at least one expense.
11. Set the total to zero. Go through the amount list and add each amount to the total.
12. Find the average by dividing the total by the number of expenses.
13. Find each category total. If a category is already in the category list, add the amount to its total. If it is new, add the category and its amount to the lists for category names and totals.
14. Find the highest expense. Start with the first amount, then compare it with each amount. Keep the larger amount and its place in the list.
15. Find the remaining budget by subtracting the total from the budget.
16. Show each category and its total.
17. Show the budget, total, remaining budget, number of expenses, average, and highest expense.
18. Check the budget:
    1. If the total is more than the budget, show how much the user went over by.
    2. If the total is the same as the budget, say the full budget was used.
    3. If the total is less than the budget, say the user is within the budget.
19. Show a thank-you message.
20. End the program.
