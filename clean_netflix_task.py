from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from pandas.api.types import is_object_dtype, is_string_dtype


ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "work" / "netflix_titles.csv"
OUTPUT_DIR = ROOT / "outputs"
CLEAN_PATH = OUTPUT_DIR / "netflix_titles_cleaned.csv"
SUMMARY_PATH = OUTPUT_DIR / "cleaning_summary.csv"
README_PATH = OUTPUT_DIR / "README.md"
NOTEBOOK_PATH = OUTPUT_DIR / "netflix_data_cleaning_task1.ipynb"


def clean_text(value):
    if pd.isna(value):
        return value
    return " ".join(str(value).strip().split())


def clean_country(value):
    if pd.isna(value):
        return value
    countries = [clean_text(part) for part in str(value).split(",")]
    countries = [part for part in countries if part]
    return ", ".join(countries) if countries else value


def build_notebook(summary: dict[str, object]) -> dict[str, object]:
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Task 1: Netflix Data Cleaning and Preprocessing\n",
                "\n",
                "This notebook cleans the Netflix Movies and TV Shows dataset using Pandas.\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import pandas as pd\n",
                "\n",
                "raw_path = 'netflix_titles.csv'\n",
                "df = pd.read_csv(raw_path)\n",
                "df.head()\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "df.shape, df.isnull().sum(), df.duplicated().sum()\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "def clean_text(value):\n",
                "    if pd.isna(value):\n",
                "        return value\n",
                "    return ' '.join(str(value).strip().split())\n",
                "\n",
                "def clean_country(value):\n",
                "    if pd.isna(value):\n",
                "        return value\n",
                "    countries = [clean_text(part) for part in str(value).split(',')]\n",
                "    countries = [part for part in countries if part]\n",
                "    return ', '.join(countries) if countries else value\n",
                "\n",
                "cleaned = df.copy()\n",
                "cleaned.columns = cleaned.columns.str.strip().str.lower().str.replace(' ', '_')\n",
                "cleaned = cleaned.drop_duplicates().reset_index(drop=True)\n",
                "\n",
                "text_columns = [column for column in cleaned.columns if pd.api.types.is_object_dtype(cleaned[column]) or pd.api.types.is_string_dtype(cleaned[column])]\n",
                "for column in text_columns:\n",
                "    cleaned[column] = cleaned[column].apply(clean_text)\n",
                "\n",
                "cleaned['country'] = cleaned['country'].apply(clean_country)\n",
                "cleaned['director'] = cleaned['director'].fillna('Unknown')\n",
                "cleaned['cast'] = cleaned['cast'].fillna('Unknown')\n",
                "cleaned['country'] = cleaned['country'].fillna('Unknown')\n",
                "cleaned['rating'] = cleaned['rating'].fillna('Not Rated')\n",
                "cleaned = cleaned.dropna(subset=['date_added']).reset_index(drop=True)\n",
                "cleaned['date_added'] = pd.to_datetime(cleaned['date_added'], format='mixed')\n",
                "cleaned['release_year'] = cleaned['release_year'].astype('int64')\n",
                "cleaned['show_id'] = cleaned['show_id'].astype('string')\n",
                "cleaned[['duration_value', 'duration_unit']] = cleaned['duration'].str.extract(r'^(\\d+)\\s+(.+)$')\n",
                "cleaned['duration_value'] = cleaned['duration_value'].astype('Int64')\n",
                "cleaned['duration_unit'] = cleaned['duration_unit'].str.lower()\n",
                "cleaned.head()\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "cleaned.isnull().sum(), cleaned.dtypes\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "cleaned.to_csv('netflix_titles_cleaned.csv', index=False, date_format='%d-%m-%Y')\n",
                "cleaned.shape\n",
            ],
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## Cleaning Summary\n",
                f"- Raw rows: {summary['raw_rows']}\n",
                f"- Cleaned rows: {summary['cleaned_rows']}\n",
                f"- Duplicate rows removed: {summary['duplicates_removed']}\n",
                f"- Rows dropped because `date_added` was missing: {summary['rows_dropped_missing_date_added']}\n",
                "- Missing `director`, `cast`, `country`, and `rating` values were filled with clear labels.\n",
                "- Text spacing was standardized and country lists were cleaned.\n",
                "- `date_added` was converted to datetime and exported as `dd-mm-yyyy`.\n",
                "- `duration_value` and `duration_unit` were added for easier analysis.\n",
            ],
        },
    ]
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.12",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    raw = pd.read_csv(RAW_PATH)

    before_missing = raw.isna().sum()
    before_rows = len(raw)
    duplicate_rows = int(raw.duplicated().sum())

    cleaned = raw.copy()
    cleaned.columns = cleaned.columns.str.strip().str.lower().str.replace(" ", "_")
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    text_columns = [
        column
        for column in cleaned.columns
        if is_object_dtype(cleaned[column]) or is_string_dtype(cleaned[column])
    ]
    for column in text_columns:
        cleaned[column] = cleaned[column].apply(clean_text)

    cleaned["country"] = cleaned["country"].apply(clean_country)

    fill_values = {
        "director": "Unknown",
        "cast": "Unknown",
        "country": "Unknown",
        "rating": "Not Rated",
    }
    cleaned = cleaned.fillna(value=fill_values)

    missing_dates = int(cleaned["date_added"].isna().sum())
    cleaned = cleaned.dropna(subset=["date_added"]).reset_index(drop=True)

    cleaned["date_added"] = pd.to_datetime(cleaned["date_added"], format="mixed")
    cleaned["release_year"] = cleaned["release_year"].astype("int64")
    cleaned["show_id"] = cleaned["show_id"].astype("string")
    cleaned[["duration_value", "duration_unit"]] = cleaned["duration"].str.extract(r"^(\d+)\s+(.+)$")
    cleaned["duration_value"] = cleaned["duration_value"].astype("Int64")
    cleaned["duration_unit"] = cleaned["duration_unit"].str.lower()

    cleaned.to_csv(CLEAN_PATH, index=False, date_format="%d-%m-%Y")

    after_missing = cleaned.isna().sum()
    summary_rows = []
    for column in raw.columns:
        cleaned_column = column.strip().lower().replace(" ", "_")
        summary_rows.append(
            {
                "column": cleaned_column,
                "missing_before": int(before_missing[column]),
                "missing_after": int(after_missing.get(cleaned_column, 0)),
            }
        )
    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(SUMMARY_PATH, index=False)

    summary = {
        "raw_rows": before_rows,
        "raw_columns": raw.shape[1],
        "cleaned_rows": len(cleaned),
        "cleaned_columns": cleaned.shape[1],
        "duplicates_removed": duplicate_rows,
        "rows_dropped_missing_date_added": missing_dates,
        "source": "https://github.com/prasertcbs/basic-dataset/blob/master/netflix_titles.csv",
    }

    README_PATH.write_text(
        "\n".join(
            [
                "# Task 1: Netflix Data Cleaning and Preprocessing",
                "",
                "## Dataset",
                "Netflix Movies and TV Shows dataset. The raw CSV used for this task was obtained from a public mirror of the Kaggle dataset:",
                summary["source"],
                "",
                "## What Was Cleaned",
                f"- Started with {summary['raw_rows']} rows and {summary['raw_columns']} columns.",
                f"- Removed {summary['duplicates_removed']} duplicate rows.",
                "- Standardized column headers to lowercase with underscores.",
                "- Trimmed extra spaces in all text columns.",
                "- Cleaned country values by removing empty comma-separated entries and normalizing spacing.",
                "- Filled missing `director`, `cast`, and `country` values with `Unknown`.",
                "- Filled missing `rating` values with `Not Rated`.",
                f"- Dropped {summary['rows_dropped_missing_date_added']} rows where `date_added` was missing because the date could not be standardized.",
                "- Converted `date_added` to a real date and exported it in `dd-mm-yyyy` format.",
                "- Kept `release_year` as an integer.",
                "- Added `duration_value` and `duration_unit` columns for easier analysis.",
                "",
                "## Output Files",
                "- `netflix_titles_cleaned.csv`: cleaned dataset ready for analysis.",
                "- `cleaning_summary.csv`: missing-value counts before and after cleaning.",
                "- `netflix_data_cleaning_task1.ipynb`: notebook version of the cleaning workflow.",
                "",
                "## Final Shape",
                f"The cleaned dataset has {summary['cleaned_rows']} rows and {summary['cleaned_columns']} columns.",
            ]
        ),
        encoding="utf-8",
    )

    NOTEBOOK_PATH.write_text(json.dumps(build_notebook(summary), indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
