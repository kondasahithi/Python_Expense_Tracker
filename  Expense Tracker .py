# Expense Tracker Project
# Simple Python Program

# Create an empty list to store expenses
expenses = []

print("===== EXPENSE TRACKER =====")

# Ask user how many expenses they want to enter
n = int(input("How many expenses do you want to enter? "))

# Loop to take expense inputs
for i in range(n):
    amount = float(input(f"Enter expense {i + 1}: "))
    expenses.append(amount)

# Calculate total expenses
total = sum(expenses)

# Display all expenses
print("\n----- Expense Details -----")
for i, expense in enumerate(expenses, start=1):
    print(f"Expense {i}: ₹{expense}")

# Display total amount
print("\nTotal Spent: ₹", total)

# Optional: Display average expense
average = total / n
print("Average Expense: ₹", round(average, 2))

print("\nThank you for using Expense Tracker!")