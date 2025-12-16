import pandas as pd
import os
from scripts.data_cleaning import remove_duplicates, handle_missing_values, standardize_text, standardize_dates
from scripts.data_transformation import filter_rows, filter_columns, aggregate_data
from scripts.data_output import save_to_csv, save_to_excel, validate_columns

def load_data(filepath):
    """Load CSV or Excel file"""
    if filepath.endswith('.csv'):
        # Try different separators and encodings
        try:
            return pd.read_csv(filepath)
        except:
            try:
                return pd.read_csv(filepath, sep=';', encoding='utf-8-sig')
            except:
                return pd.read_csv(filepath, sep=';', encoding='latin-1')
    elif filepath.endswith(('.xlsx', '.xls')):
        return pd.read_excel(filepath)
    else:
        raise ValueError("Unsupported file format. Use CSV or Excel files.")

def main():
    # Configuration
    input_file = "input/sample_customers_sa_messy.csv"  # input file
    required_columns = ["name", "email", "date", "amount"]  # Adjust as needed
    
    try:
        # Step 1: Load data
        print("Loading data...")
        df = load_data(input_file)
        print(f"Loaded {len(df)} rows and {len(df.columns)} columns")
        
        # Step 2: Validate columns
        print("Validating columns...")
        validate_columns(df, required_columns)
        print("Column validation passed")
        
        # Step 3: Clean data
        print("Cleaning data...")
        df = remove_duplicates(df)
        df = handle_missing_values(df, strategy='drop')
        df = standardize_text(df, ['name', 'email'], case='lower')
        df = standardize_dates(df, ['date'])
        print(f"After cleaning: {len(df)} rows")
        
        # Step 4: Transform data (example transformations)
        print("Transforming data...")
        # Filter rows where amount > 0
        df_filtered = filter_rows(df, 'amount', 'greater_than', 0)
        
        # Create summary by aggregating
        df_summary = aggregate_data(df_filtered, 'name', 'amount', 'sum')
        
        # Step 5: Save outputs
        print("Saving outputs...")
        save_to_csv(df_filtered, 'cleaned_data.csv')
        save_to_csv(df_summary, 'summary_data.csv')
        
        print("Data processing completed successfully!")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()