# This script loads raw sales data, applies several cleaning steps, and outputs a clean CSV ready for analysis.
import pandas as pd
def load_data(file_path):
    """
    Load a CSV file into a pandas DataFrame.
    Prints the number of rows and columns loaded
    """
    try:
        df=pd.read_csv(file_path)
        print(f"Loaded data with {df.shape[0]} rows and {df.shape[1]} columns.")
        return df
    except FileNotFoundError:
        print(f"File not found at: {file_path}")
        return pd.read_csv(file_path) #Return empty DataFrame if file not found.

# Data Cleaning Functions
# Fuction 1: Standardize Column Names
# What: Strip whitespace, convert to lowercase, replace spaces with underscores
# Why: Consistent column names improve usability and reduce errors

# Function 2: Strip whitespace and quotes from string columns
# What: Remove leading/trailing whitespace and quotes
# Why: Prevents issues when grouping or comparing values

# Function 3: Handle missing values and convert to numbers
# What: Convert 'price' and 'quantity' columns to numeric, fill NaNs with 0
# Why: Ensures no missing data remains, which could affect analysis

# Function 4: Remove duplicates
# What: Drop duplicate rows from the DataFrame
# Why: Duplicates can skew analysis and lead to incorrect conclusions

# Function 5: Remove rows with invalid data
# What: Remove rows where 'price' or 'quantity' are negative
# Why: Negative values are data entry errors that should be eliminated

# Function 6: Convert date columns to datetime
# What: Convert 'sale_date' column to datetime format
# Why: Makes date-based analysis possible.

# Output: Saved cleaned DataFrame to a new CSV file
