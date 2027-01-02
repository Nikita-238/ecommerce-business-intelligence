
import pandas as pd


def validate_data(df):

    print("Starting data validation...\n")

    required_columns = [
        "Order ID", "Date", "Status", "Fulfilment",
        "Category", "SKU", "Qty", "Amount", "currency"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        print("Missing required columns:", missing_columns)
        return False

    print("Required columns check: PASSED")

    # Data quality checks
    duplicate_count = df.duplicated().sum()
    missing_dates = df["Date"].isna().sum()
    negative_qty = (df["Qty"] < 0).sum()
    negative_amount = (df["Amount"] < 0).sum()
    zero_qty = (df["Qty"] == 0).sum()
    missing_amount = df["Amount"].isna().sum()

    invalid_currency = (
        df["currency"].notna() &
        (df["currency"] != "INR")
    ).sum()

    print("Exact duplicate rows:", duplicate_count)
    print("Missing dates:", missing_dates)
    print("Negative quantities:", negative_qty)
    print("Negative amounts:", negative_amount)
    print("Zero quantities:", zero_qty)
    print("Missing Amount values:", missing_amount)
    print("Non-INR currency values:", invalid_currency)
    print("Total records:", len(df))

    # Critical checks determine pipeline success
    validation_passed = (
        missing_dates == 0
        and negative_qty == 0
        and negative_amount == 0
        and invalid_currency == 0
    )

    print("\nDuplicate records require investigation:",
          duplicate_count)

    print(
        "\nValidation result:",
        "PASSED" if validation_passed else "FAILED"
    )

    return validation_passed
