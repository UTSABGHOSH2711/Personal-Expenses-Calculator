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
