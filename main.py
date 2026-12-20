budget = float(input("Enter your monthly budget: "))
while budget <= 0:
    print("Budget must be more than 0.")
    budget = float(input("Enter your monthly budget: "))

amounts = []
categories = []
descriptions = []

more = "y"
while more == "y" or more == "Y":
    amount = float(input("Enter expense amount: "))
    while amount <= 0:
        print("Amount must be more than 0.")
        amount = float(input("Enter expense amount: "))

    category = input("Enter expense category: ")
    description = input("Enter short description: ")

    amounts.append(amount)
    categories.append(category)
    descriptions.append(description)

    more = input("Add another expense? (y/n): ")

total = 0
for value in amounts:
    total = total + value

remaining = budget - total
average = total / len(amounts)

highest_amount = amounts[0]
highest_category = categories[0]
highest_description = descriptions[0]
for i in range(len(amounts)):
    if amounts[i] > highest_amount:
        highest_amount = amounts[i]
        highest_category = categories[i]
        highest_description = descriptions[i]

category_names = []
category_totals = []
for i in range(len(amounts)):
    if categories[i] in category_names:
        pos = category_names.index(categories[i])
        category_totals[pos] = category_totals[pos] + amounts[i]
    else:
        category_names.append(categories[i])
        category_totals.append(amounts[i])

print()
print("All Expenses:")
for i in range(len(amounts)):
    print(i + 1, "-", descriptions[i], "|", categories[i], "|", round(amounts[i], 2))

print()
print("Category-wise Expenses:")
for i in range(len(category_names)):
    print(category_names[i], ":", round(category_totals[i], 2))

print()
print("Final Expense Summary:")
print("Monthly Budget:", round(budget, 2))
print("Total Expenditure:", round(total, 2))
print("Remaining Budget:", round(remaining, 2))
print("Average Expense:", round(average, 2))
print("Highest Expense:", round(highest_amount, 2), "-", highest_description, "-", highest_category)

print()
if total > budget:
    print("Warning: You have exceeded your budget by", round(total - budget, 2))
elif total == budget:
    print("Note: You used your full budget.")
else:
    print("Good job! You are within your budget.")
