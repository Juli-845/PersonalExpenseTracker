import numpy as np
import pandas as pd
import os

print("\nproject set up process completed successfully!")


FILE_NAME = "expenses.csv"

# Load existing expenses
if os.path.exists(FILE_NAME):
    df = pd.read_csv(FILE_NAME)
else:
    df = pd.DataFrame(columns = [
        "Date", "Category", "Description", "Amount"
    ])

# Take expense details from user
Date=input("Enter date(YYYY-MM-DD):")
Category=input("Enter Category like (Food, Travel):")
Description=input("Enter Description like (Lunch, Bus fare):")
Amount=float(input("Enter Amount:"))

#Create a new expense
new_expense = {
    "Date":Date,
    "Category":Category,
    "Description":Description,
    "Amount":Amount
}

# Add expense to DataFrame
df.loc[len(df)] = new_expense

# Save expenses
df.to_csv(FILE_NAME, index=False)

print("Expense added successfully!")

#Display expense
print("Expense:")
print(df)

# Convert Amount column into NumPy array
amounts = df["Amount"].to_numpy()

# Total expense
total = np.sum(amounts)

# Average expense
average = np.mean(amounts)

# Highest expense
highest = np.max(amounts)

# Lowest expense
lowest = np.min(amounts)

print("\n===== EXPENSE SUMMARY =====")

print("Total Expense: ₹", total)
print("Average Expense: ₹", average)
print("Highest Expense: ₹", highest)
print("Lowest Expense: ₹", lowest)
