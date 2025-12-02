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
def standardize_column_names(df):
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    return df

# Function 2: Strip whitespace and quotes from string columns
# What: Remove leading/trailing whitespace and quotes
# Why: Prevents issues when grouping or comparing values
def clean_string_columns(df):
    str_cols = df.select_dtypes(include=['object']).columns
    for col in str_cols:
        df[col] = df[col].str.strip().str.strip('"').str.strip()
    return df

# Function 3: Handle missing values and convert to numbers
# What: Convert 'price' and 'quantity' columns to numeric, fill NaNs with 0
# Why: Ensures no missing data remains, which could affect analysis
def handle_missing_and_convert(df):
    numeric_cols = ['price', 'quantity']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    return df

# Function 4: Remove duplicates
# What: Drop duplicate rows from the DataFrame
# Why: Duplicates can skew analysis and lead to incorrect conclusions
def remove_duplicates(df):
    df = df.drop_duplicates()
    return df

# Function 5: Remove rows with invalid data
# What: Remove rows where 'price' or 'quantity' are negative
# Why: Negative values are data entry errors that should be eliminated
def remove_invalid_data(df):
    if 'price' in df.columns:
        df = df[df['price'] > 0]
    if 'qty' in df.columns:
        df = df[df['qty'] >= 0]
    return df

# Function 6: Convert date columns to datetime
# What: Convert 'sale_date' column to datetime format
# Why: Makes date-based analysis possible.
def convert_date_columns(df):
    if "date_sold" in df.columns:
        df["date_sold"] = pd.to_datetime(df["date_sold"], errors='coerce')
    return df

# Output: Saved cleaned DataFrame to a new CSV file
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    clean_path = "data/processed/sales_data_clean.csv"
    df_raw = load_data(raw_path)
    df_clean = standardize_column_names(df_raw)
    df_clean = clean_string_columns(df_clean)
    df_clean = handle_missing_and_convert(df_clean)
    df_clean = remove_duplicates(df_clean)
    df_clean = remove_invalid_data(df_clean)
    df_clean = convert_date_columns(df_clean)
    df_clean.to_csv(clean_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
    