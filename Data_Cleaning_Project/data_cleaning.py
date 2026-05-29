# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# STEP 1: Load Excel Dataset
# -----------------------------

df = pd.read_excel("sales_data.xlsx", engine="openpyxl")

print("========== ORIGINAL DATA ==========")
print(df)

# -----------------------------
# STEP 2: Handle Missing Values
# -----------------------------

# Fill missing Sales values with average
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Fill missing Rating values with average
df["Rating"] = df["Rating"].fillna(df["Rating"].mean())

# -----------------------------
# STEP 3: Remove Duplicate Rows
# -----------------------------

df = df.drop_duplicates()

# -----------------------------
# STEP 4: Fix Inconsistent Data
# -----------------------------

# Convert city names into proper format
df["City"] = df["City"].str.title()

# -----------------------------
# STEP 5: Save Cleaned Data
# -----------------------------

df.to_excel("cleaned_sales_data.xlsx", index=False)

# -----------------------------
# STEP 6: Generate Report
# -----------------------------

print("\n========== SUMMARY REPORT ==========")

total_sales = df["Sales"].sum()

average_rating = df["Rating"].mean()

print("Total Sales:", total_sales)

print("Average Rating:", round(average_rating, 2))

# -----------------------------
# STEP 7: Create Visualization
# -----------------------------

city_sales = df.groupby("City")["Sales"].sum()

city_sales.plot(kind="bar")

plt.title("Sales by City")

plt.xlabel("City")

plt.ylabel("Total Sales")

plt.show()

# -----------------------------
# STEP 8: Completion Message
# -----------------------------

print("\nProject Completed Successfully!")
