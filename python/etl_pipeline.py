
import pandas as pd
from pathlib import Path

from data_cleaning import clean_data
from data_validation import validate_data


# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# File locations
RAW_FILE = PROJECT_DIR / "data" / "raw" / "Amazon Sale Report.csv"
PROCESSED_FILE = PROJECT_DIR / "data" / "processed" / "amazon_sales_cleaned.csv"


def run_pipeline():

    print("Starting ETL Pipeline...\n")

    # 1. Extract
    print("Step 1: Reading raw dataset...")

    df = pd.read_csv(RAW_FILE)

    print("Raw dataset shape:", df.shape)

    # 2. Transform
    print("\nStep 2: Cleaning dataset...")

    df_clean = clean_data(df)

    print("Cleaned dataset shape:", df_clean.shape)

    # 3. Validate
    print("\nStep 3: Validating dataset...")

    validation_result = validate_data(df_clean)

    if not validation_result:
        print("\nPipeline stopped: Validation failed.")
        return

    # 4. Load
    print("\nStep 4: Saving processed dataset...")

    PROCESSED_FILE.parent.mkdir(parents=True, exist_ok=True)

    df_clean.to_csv(PROCESSED_FILE, index=False)

    print("Processed dataset saved successfully.")
    print("Output location:", PROCESSED_FILE)

    print("\nETL Pipeline completed!")


if __name__ == "__main__":
    run_pipeline()
