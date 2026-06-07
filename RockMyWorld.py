import pandas as pd

# Create a dictionary for 3 employees
employees = {
    "Employee_ID": [101, 102, 103],
    "Name": ["John", "Sarah", "Mike"],
    "Role": ["Manager", None, "Developer"],
    "Salary": [500, None, 450],
    "Department": ["Sales", "HR", None]
}

# Create a DataFrame
df = pd.DataFrame(employees)

print("Original DataFrame:")
print(df)

# Print the first 2 rows
print("\nFirst 2 rows:")
print(df.head(2))

# Print the last 2 rows
print("\nLast 2 rows:")
print(df.tail(2))

# Check the total number of null values
total_nulls = df.isnull().sum().sum()
print("\nTotal number of null values:", total_nulls)

# Print detailed information about the DataFrame
print("\nDataFrame Information:")
df.info()

# Drop all rows with null values
df_no_null_rows = df.dropna()

print("\nDataFrame after dropping rows with null values:")
print(df_no_null_rows)

# Drop all columns with null values
df_no_null_columns = df.dropna(axis=1)

print("\nDataFrame after dropping columns with null values:")
print(df_no_null_columns)

# Fill null values in Salary column with 300
df_salary_filled = df.copy()
df_salary_filled["Salary"] = df_salary_filled["Salary"].fillna(300)

print("\nDataFrame after filling null Salary values with 300:")
print(df_salary_filled)

# Fill null values in Role column with 'CEO'
df_role_filled = df.copy()
df_role_filled["Role"] = df_role_filled["Role"].fillna("CEO")

print("\nDataFrame after filling null Role values with 'CEO':")
print(df_role_filled)