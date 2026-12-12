
import pandas as pd

# 1. Load the original dataset
df = pd.read_csv("cars_small.csv")

print("Before cleaning:")
print("Rows:", len(df))

# 2. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 3. Remove fully duplicated rows
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

print("\nDuplicates removed:", duplicates)

# 4. Save the cleaned dataset
df.to_csv("cars_cleaned.csv", index=False)

print("\nAfter cleaning:")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nCleaned dataset saved as cars_cleaned.csv")
