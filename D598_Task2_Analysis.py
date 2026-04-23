#!/usr/bin/env python3
"""
D598 Task 2 Data Analysis Program
=================================

This program performs comprehensive data analysis on the D598 Data Set including:
- Data import and validation
- Duplicate detection
- State-based statistical analysis
- Financial ratio calculations
- Data filtering and concatenation

Author: Generated for D598 Task 2
Date: April 23, 2026
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

def setup_directories():
    """Create output directories for analysis results."""
    output_dir = Path("analysis_output")
    output_dir.mkdir(exist_ok=True)
    return output_dir

def import_data(file_path):
    """
    Import the data file into a pandas DataFrame.

    Args:
        file_path (str): Path to the Excel file

    Returns:
        pd.DataFrame: Loaded DataFrame
    """
    try:
        df = pd.read_excel(file_path)
        print(f"✓ Successfully loaded data from {file_path}")
        print(f"  - Records: {len(df)}")
        print(f"  - Columns: {len(df.columns)}")
        print(f"  - Column names: {list(df.columns)}")
        return df
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return None

def identify_duplicates(df):
    """
    Identify any duplicate rows in the data set.

    Args:
        df (pd.DataFrame): Input DataFrame

    Returns:
        dict: Dictionary containing duplicate analysis results
    """
    print("\n" + "="*60)
    print("DUPLICATE ANALYSIS")
    print("="*60)

    # Check for complete row duplicates
    complete_duplicates = df.duplicated()
    complete_dup_count = complete_duplicates.sum()

    # Check for duplicate Business IDs
    id_duplicates = df.duplicated(subset=['Business ID'], keep=False)
    id_dup_count = id_duplicates.sum()

    print(f"Complete row duplicates: {complete_dup_count}")
    print(f"Duplicate Business IDs: {id_dup_count}")

    results = {
        'complete_duplicates': complete_dup_count,
        'id_duplicates': id_dup_count,
        'duplicate_rows': df[complete_duplicates] if complete_dup_count > 0 else pd.DataFrame(),
        'duplicate_ids': df[id_duplicates] if id_dup_count > 0 else pd.DataFrame()
    }

    if complete_dup_count == 0 and id_dup_count == 0:
        print("✓ No duplicates found - dataset is clean")
    else:
        print("⚠ Duplicates detected - review required")

    return results

def group_by_state_statistics(df, output_dir):
    """
    Group all IDs by state, then run descriptive statistics (mean, median, min, & max)
    for all numeric variables by state and store this result as a new data frame.

    Args:
        df (pd.DataFrame): Input DataFrame
        output_dir (Path): Output directory path

    Returns:
        pd.DataFrame: State statistics DataFrame
    """
    print("\n" + "="*60)
    print("STATE-BASED STATISTICAL ANALYSIS")
    print("="*60)

    # Identify numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    print(f"Numeric columns for analysis: {numeric_cols}")

    # Group by state and calculate statistics
    state_stats = df.groupby('Business State')[numeric_cols].agg(['mean', 'median', 'min', 'max'])

    # Flatten column index for better readability
    state_stats.columns = ['_'.join(col).strip() for col in state_stats.columns.values]

    print(f"✓ Statistics calculated for {len(state_stats)} states")
    print(f"  - Total statistics columns: {len(state_stats.columns)}")

    # Export to CSV
    output_file = output_dir / "D598_Task2_State_Statistics.csv"
    state_stats.to_csv(output_file)
    print(f"✓ Results exported to: {output_file}")

    return state_stats

def filter_negative_debt_equity(df, output_dir):
    """
    Filter the data frame to identify all businesses with debt-to-equity ratios that are negative.

    Args:
        df (pd.DataFrame): Input DataFrame
        output_dir (Path): Output directory path

    Returns:
        pd.DataFrame: Filtered DataFrame with negative debt-to-equity ratios
    """
    print("\n" + "="*60)
    print("NEGATIVE DEBT-TO-EQUITY RATIO ANALYSIS")
    print("="*60)

    # Filter for negative debt-to-equity ratios
    negative_debt_equity = df[df['Debt to Equity'] < 0]

    print(f"Businesses with negative debt-to-equity ratios: {len(negative_debt_equity)}")

    if len(negative_debt_equity) > 0:
        print("\nBusinesses with negative debt-to-equity ratios:")
        for idx, row in negative_debt_equity.iterrows():
            print(f"  - Business ID {row['Business ID']}: {row['Business State']} "
                  f"(Ratio: {row['Debt to Equity']:.4f})")

        # Export to CSV
        output_file = output_dir / "D598_Negative_Debt_Equity.csv"
        negative_debt_equity.to_csv(output_file, index=False)
        print(f"✓ Results exported to: {output_file}")
    else:
        print("✓ No businesses found with negative debt-to-equity ratios")

    return negative_debt_equity

def create_debt_to_income_ratio(df, output_dir):
    """
    Create a new data frame that provides the debt-to-income ratio for every business
    in the data set. Debt-to-income ratio is defined as long-term debt divided by revenue.

    Args:
        df (pd.DataFrame): Input DataFrame
        output_dir (Path): Output directory path

    Returns:
        pd.DataFrame: DataFrame with debt-to-income ratios
    """
    print("\n" + "="*60)
    print("DEBT-TO-INCOME RATIO CALCULATION")
    print("="*60)

    # Calculate debt-to-income ratio
    # Handle potential division by zero
    df_copy = df.copy()
    df_copy['Debt to Income Ratio'] = np.where(
        df_copy['Total Revenue'] != 0,
        df_copy['Total Long-term Debt'] / df_copy['Total Revenue'],
        np.nan  # Set to NaN if revenue is zero
    )

    # Create new DataFrame with relevant columns
    debt_income_df = df_copy[['Business ID', 'Business State', 'Debt to Income Ratio']].copy()

    print(f"✓ Debt-to-income ratios calculated for {len(debt_income_df)} businesses")

    # Check for any NaN values (division by zero)
    nan_count = debt_income_df['Debt to Income Ratio'].isna().sum()
    if nan_count > 0:
        print(f"⚠ Warning: {nan_count} businesses have zero revenue (ratio set to NaN)")

    # Summary statistics
    valid_ratios = debt_income_df['Debt to Income Ratio'].dropna()
    if len(valid_ratios) > 0:
        print(".4f"
              ".4f"
              ".4f")

    # Export to CSV
    output_file = output_dir / "D598_Debt_to_Income_Ratios.csv"
    debt_income_df.to_csv(output_file, index=False)
    print(f"✓ Results exported to: {output_file}")

    return debt_income_df

def concatenate_dataframes(original_df, debt_income_df, output_dir):
    """
    Concatenate the debt-to-income ratio data frame you created with the original data frame.

    Args:
        original_df (pd.DataFrame): Original DataFrame
        debt_income_df (pd.DataFrame): Debt-to-income ratio DataFrame
        output_dir (Path): Output directory path

    Returns:
        pd.DataFrame: Concatenated DataFrame
    """
    print("\n" + "="*60)
    print("DATAFRAME CONCATENATION")
    print("="*60)

    # Merge the DataFrames on Business ID
    concatenated_df = pd.merge(
        original_df,
        debt_income_df[['Business ID', 'Debt to Income Ratio']],
        on='Business ID',
        how='left'
    )

    print(f"✓ DataFrames concatenated successfully")
    print(f"  - Original shape: {original_df.shape}")
    print(f"  - Concatenated shape: {concatenated_df.shape}")
    print(f"  - New column added: Debt to Income Ratio")

    # Export to CSV
    output_file = output_dir / "D598_Concatenated_Data.csv"
    concatenated_df.to_csv(output_file, index=False)
    print(f"✓ Results exported to: {output_file}")

    return concatenated_df

def generate_summary_report(df, duplicate_results, state_stats, negative_debt_equity,
                          debt_income_df, concatenated_df, output_dir):
    """
    Generate a comprehensive summary report of all analysis results.

    Args:
        df: Original DataFrame
        duplicate_results: Results from duplicate analysis
        state_stats: State statistics DataFrame
        negative_debt_equity: Negative debt-to-equity DataFrame
        debt_income_df: Debt-to-income ratio DataFrame
        concatenated_df: Final concatenated DataFrame
        output_dir: Output directory path
    """
    print("\n" + "="*80)
    print("ANALYSIS SUMMARY REPORT")
    print("="*80)

    report = f"""
D598 TASK 2 DATA ANALYSIS - SUMMARY REPORT
==========================================

EXECUTION DATE: April 23, 2026
DATA SOURCE: D598 Data Set.xlsx

1. DATA IMPORT
--------------
- Records loaded: {len(df)}
- Columns: {len(df.columns)}
- Column names: {', '.join(df.columns.tolist())}

2. DUPLICATE ANALYSIS
--------------------
- Complete row duplicates: {duplicate_results['complete_duplicates']}
- Duplicate Business IDs: {duplicate_results['id_duplicates']}
- Status: {'✓ CLEAN' if duplicate_results['complete_duplicates'] == 0 and duplicate_results['id_duplicates'] == 0 else '⚠ REQUIRES REVIEW'}

3. STATE STATISTICS
------------------
- States analyzed: {len(state_stats)}
- Statistics calculated: mean, median, min, max
- Numeric variables: {len([col for col in state_stats.columns if not col.startswith('Business ID')])}
- Output file: D598_Task2_State_Statistics.csv

4. NEGATIVE DEBT-TO-EQUITY ANALYSIS
----------------------------------
- Businesses with negative ratios: {len(negative_debt_equity)}
- Output file: D598_Negative_Debt_Equity.csv

5. DEBT-TO-INCOME RATIO CALCULATION
----------------------------------
- Ratios calculated: {len(debt_income_df)}
- Valid ratios: {debt_income_df['Debt to Income Ratio'].notna().sum()}
- NaN values (zero revenue): {debt_income_df['Debt to Income Ratio'].isna().sum()}
- Output file: D598_Debt_to_Income_Ratios.csv

6. DATA CONCATENATION
--------------------
- Original DataFrame shape: {df.shape}
- Final DataFrame shape: {concatenated_df.shape}
- New column added: Debt to Income Ratio
- Output file: D598_Concatenated_Data.csv

FILES GENERATED
===============
1. D598_Task2_State_Statistics.csv - State-based descriptive statistics
2. D598_Negative_Debt_Equity.csv - Businesses with negative debt-to-equity ratios
3. D598_Debt_to_Income_Ratios.csv - Debt-to-income ratios for all businesses
4. D598_Concatenated_Data.csv - Original data with debt-to-income ratios added

ANALYSIS COMPLETE ✓
==================
All tasks completed successfully. Review output files in the 'analysis_output' directory.
"""

    # Save report to file
    report_file = output_dir / "D598_Analysis_Summary_Report.txt"
    with open(report_file, 'w') as f:
        f.write(report)

    print(report)
    print(f"✓ Summary report saved to: {report_file}")

def main():
    """
    Main function to execute the complete D598 Task 2 analysis.
    """
    print("D598 TASK 2 DATA ANALYSIS PROGRAM")
    print("="*50)
    print("Starting comprehensive data analysis...")

    # Setup
    output_dir = setup_directories()

    # 1. Import data
    data_file = r"C:\Users\PAT_E\Downloads\D598 Data Set.xlsx"
    df = import_data(data_file)

    if df is None:
        print("✗ Program terminated due to data loading error")
        return

    # 2. Identify duplicates
    duplicate_results = identify_duplicates(df)

    # 3. Group by state and compute statistics
    state_stats = group_by_state_statistics(df, output_dir)

    # 4. Filter negative debt-to-equity ratios
    negative_debt_equity = filter_negative_debt_equity(df, output_dir)

    # 5. Create debt-to-income ratio DataFrame
    debt_income_df = create_debt_to_income_ratio(df, output_dir)

    # 6. Concatenate DataFrames
    concatenated_df = concatenate_dataframes(df, debt_income_df, output_dir)

    # 7. Generate summary report
    generate_summary_report(df, duplicate_results, state_stats, negative_debt_equity,
                          debt_income_df, concatenated_df, output_dir)

    print("\n" + "="*80)
    print("PROGRAM EXECUTION COMPLETE ✓")
    print("="*80)
    print(f"All results saved to: {output_dir.absolute()}")
    print("Generated files:")
    for file in output_dir.glob("*.csv"):
        print(f"  - {file.name}")
    print(f"  - D598_Analysis_Summary_Report.txt")

if __name__ == "__main__":
    main()