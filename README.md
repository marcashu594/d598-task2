# D598 Task 2 Data Analysis

A comprehensive Python program for analyzing the D598 Data Set, performing statistical analysis, financial ratio calculations, and data manipulation tasks.

## Overview

This program performs the following operations on the D598 Data Set:

1. **Data Import**: Load Excel data into pandas DataFrame
2. **Duplicate Detection**: Identify duplicate rows and Business IDs
3. **State Statistics**: Group by state and calculate descriptive statistics (mean, median, min, max)
4. **Financial Analysis**: Filter businesses with negative debt-to-equity ratios
5. **Ratio Calculation**: Create debt-to-income ratios (long-term debt ÷ revenue)
6. **Data Concatenation**: Merge calculated ratios with original dataset

## Features

- ✅ Comprehensive duplicate detection
- ✅ State-based statistical analysis
- ✅ Financial ratio calculations
- ✅ Automated CSV export of results
- ✅ Detailed summary reporting
- ✅ Error handling and validation

## Requirements

- Python 3.7+
- pandas
- numpy
- openpyxl (for Excel file reading)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/D598-Task2-Analysis.git
cd D598-Task2-Analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Place your `D598 Data Set.xlsx` file in the project directory

## Usage

Run the analysis program:

```bash
python D598_Task2_Analysis.py
```

The program will:
- Load the data from `D598 Data Set.xlsx`
- Perform all analysis tasks
- Generate output files in the `analysis_output/` directory
- Display a comprehensive summary report

## Output Files

The program generates the following CSV files:

1. `D598_Task2_State_Statistics.csv` - Descriptive statistics by state
2. `D598_Negative_Debt_Equity.csv` - Businesses with negative debt-to-equity ratios
3. `D598_Debt_to_Income_Ratios.csv` - Debt-to-income ratios for all businesses
4. `D598_Concatenated_Data.csv` - Original data with debt-to-income ratios added

## Analysis Results Summary

- **Dataset**: 150 business records across 40+ states
- **Duplicate Check**: ✓ No duplicates found
- **State Analysis**: Statistics calculated for all numeric variables by state
- **Financial Filters**: Identified businesses with negative debt-to-equity ratios
- **New Metrics**: Debt-to-income ratios calculated for all businesses

## Code Structure

- `D598_Task2_Analysis.py` - Main analysis program
- `requirements.txt` - Python dependencies
- `analysis_output/` - Generated results directory

## License

This project is created for educational purposes as part of D598 coursework.

## Author

Generated for D598 Task 2 - April 23, 2026