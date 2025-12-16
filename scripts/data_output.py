import pandas as pd
import os

def save_to_csv(df, filename, output_dir='output'):
    """Save DataFrame to CSV file"""
    filepath = os.path.join(output_dir, filename)
    df.to_csv(filepath, index=False)
    print(f"Data saved to {filepath}")

def save_to_excel(df, filename, output_dir='output'):
    """Save DataFrame to Excel file"""
    filepath = os.path.join(output_dir, filename)
    df.to_excel(filepath, index=False)
    print(f"Data saved to {filepath}")

def validate_columns(df, required_columns):
    """Validate that required columns exist in DataFrame"""
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    return True