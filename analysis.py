import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("expenses.csv")

# Show first few rows
print("First 5 rows of the dataset:")
print(df.head())

# Total spending
total_spent = df["Amount"].sum()
print("\nTotal amount spent:", total_spent)

# Spending by category
category_spending = df.groupby("Category")["Amount"].sum()

print("\nSpending by category:")
print(category_spending)

# Bar chart
category_spending.plot(kind="bar")
plt.title("Spending by Category")
plt.ylabel("Amount")
plt.xlabel("Category")
plt.tight_layout()
plt.show()

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Daily spending
daily_spending = df.groupby("Date")["Amount"].sum()

# Line chart
daily_spending.plot(kind="line", marker="o")
plt.title("Daily Spending Trend")
plt.ylabel("Amount")
plt.xlabel("Date")
plt.tight_layout()
plt.show()

# Pie chart
category_spending.plot(kind="pie", autopct="%1.1f%%")
plt.title("Spending Distribution by Category")
plt.ylabel("")  # Hide y-label
plt.tight_layout()
plt.show()

# Spending by payment method
payment_spending = df.groupby("Payment_Method")["Amount"].sum()

print("\nSpending by payment method:")
print(payment_spending)

# Bar chart for payment method
payment_spending.plot(kind="bar")
plt.title("Spending by Payment Method")
plt.ylabel("Amount")
plt.xlabel("Payment Method")
plt.tight_layout()
plt.show()
