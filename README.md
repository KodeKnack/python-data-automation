# Python Data Automation Tool

A lightweight Python tool for automating data cleaning and transformation tasks on CSV and Excel files.

## Core Features

- **Data Loading**: Load CSV and Excel files with validation
- **Data Cleaning**: Remove duplicates, handle missing values, standardize text and dates
- **Data Transformation**: Filter rows/columns, aggregate data (sum, count, average)
- **Data Output**: Export cleaned data to CSV or Excel formats

## Project Structure

```
python-data-automation/
├── input/              # Input data files
├── output/             # Processed output files
├── scripts/            # Core modules
│   ├── data_cleaning.py
│   ├── data_transformation.py
│   └── data_output.py
├── main.py             # Main execution script
├── requirements.txt    # Python dependencies
└── README.md
```

## Installation (Mac)

1. **Clone or download this project**
2. **Install Python 3.11+ if not already installed**
3. **Install dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

## How to Use

1. **Place your data file** in the `input/` folder
2. **Edit main.py** to configure:
   - Input file path
   - Required columns for validation
   - Cleaning and transformation settings
3. **Run the tool:**
   ```bash
   python3 main.py
   ```
4. **Check results** in the `output/` folder

## Example

**Input** (`input/sample_data.csv`):
```csv
name,email,date,amount
John Doe,JOHN@EMAIL.COM,2023-12-01,100.50
Jane Smith,jane@email.com,12/02/2023,250.75
John Doe,JOHN@EMAIL.COM,2023-12-01,100.50
```

**Output** (`output/cleaned_data.csv`):
```csv
name,email,date,amount
john doe,john@email.com,2023-12-01,100.5
jane smith,jane@email.com,2023-12-02,250.75
```

## Customization

Modify `main.py` to adjust:
- Input file path and required columns
- Cleaning strategies (drop/fill missing values)
- Text standardization (upper/lower case)
- Date columns to standardize
- Filtering and aggregation rules

## Requirements

- Python 3.11+
- pandas >= 2.0.0
- numpy >= 1.24.0
- openpyxl >= 3.1.0