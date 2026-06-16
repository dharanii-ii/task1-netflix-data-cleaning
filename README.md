# Task 1: Netflix Data Cleaning and Preprocessing

## Dataset
Netflix Movies and TV Shows dataset. The raw CSV used for this task was obtained from a public mirror of the Kaggle dataset:
https://github.com/prasertcbs/basic-dataset/blob/master/netflix_titles.csv

## What Was Cleaned
- Started with 6234 rows and 12 columns.
- Removed 0 duplicate rows.
- Standardized column headers to lowercase with underscores.
- Trimmed extra spaces in all text columns.
- Cleaned country values by removing empty comma-separated entries and normalizing spacing.
- Filled missing `director`, `cast`, and `country` values with `Unknown`.
- Filled missing `rating` values with `Not Rated`.
- Dropped 11 rows where `date_added` was missing because the date could not be standardized.
- Converted `date_added` to a real date and exported it in `dd-mm-yyyy` format.
- Kept `release_year` as an integer.
- Added `duration_value` and `duration_unit` columns for easier analysis.

## Output Files
- `netflix_titles.csv`: raw dataset used for cleaning.
- `clean_netflix_task.py`: Python script used to clean the dataset and generate outputs.
- `netflix_titles_cleaned.csv`: cleaned dataset ready for analysis.
- `cleaning_summary.csv`: missing-value counts before and after cleaning.
- `netflix_data_cleaning_task1.ipynb`: notebook version of the cleaning workflow.

## Final Shape
The cleaned dataset has 6223 rows and 14 columns.
