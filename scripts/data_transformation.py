import pandas as pd

def filter_rows(df, column, condition, value):
    """Filter rows based on condition"""
    if condition == 'equals':
        return df[df[column] == value]
    elif condition == 'greater_than':
        return df[df[column] > value]
    elif condition == 'less_than':
        return df[df[column] < value]
    elif condition == 'contains':
        return df[df[column].str.contains(str(value), na=False)]
    return df

def filter_columns(df, columns_to_keep):
    """Keep only specified columns"""
    return df[columns_to_keep]

def aggregate_data(df, group_by_column, agg_column, operation):
    """Aggregate data by grouping"""
    if operation == 'sum':
        return df.groupby(group_by_column)[agg_column].sum().reset_index()
    elif operation == 'count':
        return df.groupby(group_by_column)[agg_column].count().reset_index()
    elif operation == 'average':
        return df.groupby(group_by_column)[agg_column].mean().reset_index()
    return df