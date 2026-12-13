import numpy as np
import pandas as pd
import os

print("\nproject set up process completed successfully!")

# data = {
#     "Date": ["2026-12-01", "2026-12-02", "2026-12-03"],
#     "Category": ["Food", "Travel", "Shopping"],
#     "Description": ["Lunch", "Bus fare", "Notebook"],
#     "Amount": [120, 40, 150]
# }

# df = pd.DataFrame(data)

# print(df)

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
print("Your Expense:")
print(df)