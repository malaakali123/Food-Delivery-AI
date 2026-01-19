import pandas as pd
import numpy as np

# Load a sample of the dataset to avoid memory issues
file_path = "datasets/raw/zomato.csv"
try:
    # Try different encodings
    df_sample = pd.read_csv(file_path, nrows=5000, encoding='utf-8')
    print("Dataset Sample Info (utf-8):")
except UnicodeDecodeError:
    df_sample = pd.read_csv(file_path, nrows=5000, encoding='latin1')
    print("Dataset Sample Info (latin1):")

try:
    print(df_sample.info())
    print("\nColumns:")
    print(df_sample.columns.tolist())
    print("\nHead (Subset):")
    # Avoid printing long columns like reviews_list
    cols_to_print = [c for c in df_sample.columns if c != 'reviews_list']
    print(df_sample[cols_to_print].head().to_string())
    print("\nNull Values (Sample):")
    print(df_sample.isnull().sum())
    
    # Check data types and unique counts for categorical columns
    print("\nCategorical Column Unique Counts:")
    cat_cols = ['online_order', 'book_table', 'location', 'rest_type', 'listed_in(type)', 'listed_in(city)']
    for col in cat_cols:
        if col in df_sample.columns:
            print(f"{col}: {df_sample[col].nunique()} unique values")

except Exception as e:
    print(f"Error during inspection: {e}")
