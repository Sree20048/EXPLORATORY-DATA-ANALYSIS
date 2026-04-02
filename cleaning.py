import pandas as pd

df = pd.read_csv("data.csv")

# Fix missing values (NO inplace)
df['age'] = df['age'].fillna(df['age'].mean())
df['salary'] = df['salary'].fillna(df['salary'].mean())
df['city'] = df['city'].fillna("Unknown")

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned Data:\n", df)