import pandas as pd
import numpy as np
from datetime import datetime

def remove_duplicates(df):
    """Remove duplicate rows from DataFrame"""
    return df.drop_duplicates()

def handle_missing_values(df, strategy='drop'):
    """Handle missing values in DataFrame"""
    if strategy == 'drop':
        return df.dropna()
    elif strategy == 'fill_mean':
        return df.fillna(df.mean(numeric_only=True))
    elif strategy == 'fill_zero':
        return df.fillna(0)
    return df

def standardize_text(df, columns, case='lower'):
    """Standardize text in specified columns"""
    df_copy = df.copy()
    for col in columns:
        if col in df_copy.columns:
            if case == 'lower':
                df_copy[col] = df_copy[col].astype(str).str.lower()
            elif case == 'upper':
                df_copy[col] = df_copy[col].astype(str).str.upper()
    return df_copy

def standardize_dates(df, date_columns):
    """Standardize date columns to YYYY-MM-DD format"""
    df_copy = df.copy()
    for col in date_columns:
        if col in df_copy.columns:
            df_copy[col] = pd.to_datetime(df_copy[col], errors='coerce').dt.strftime('%Y-%m-%d')
    return df_copy