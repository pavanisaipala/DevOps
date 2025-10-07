
expenses = []
for i in range(1, 8):
    expense = float(input(f"Enter expense for day {i}: "))
    expenses.append(expense)


total_expense = sum(expenses)
average_expense = total_expense / len(expenses)

print("\nTotal expense:", total_expense)
print("Average expense:", average_expense)


expense_summary = {
    "Total": total_expense,
    "Average": average_expense
}

print("\nExpense Summary Dictionary:", expense_summary)


highest_expense, lowest_expense = max(expenses), min(expenses)


print("\nHighest expense in a day:", highest_expense)
print("Lowest expense in a day:", lowest_expense)
