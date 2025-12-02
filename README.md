This script cleans raw sales data by performing the following tasks:
1. Load raw CSV data
2. Standardize column names
3. Clean string fields (trim whitespaces/quotes)
4. Convert numeric columns (price,qty)
5. Remove duplicates
6. Remove invalid or zero price/qty rows
7. Convert date columns to datetime
8. Saved cleaned data to data/processed/
Run with:
python src/data_cleaning.py
or
python3 src/data_cleaning.py
