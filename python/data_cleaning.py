
import pandas as pd


def clean_data(df):
    """
    Clean the Amazon India sales dataset.

    Parameters:
        df (DataFrame): Raw sales dataset.

    Returns:
        DataFrame: Cleaned sales dataset.
    """

    # Create a copy so the original dataset remains unchanged
    df_clean = df.copy()

    # Remove unnecessary columns
    df_clean.drop(
        columns=["index", "Unnamed: 22"],
        errors="ignore",
        inplace=True
    )

    # Remove leading and trailing spaces from text columns
    text_columns = df_clean.select_dtypes(include="str").columns

    for col in text_columns:
        df_clean[col] = df_clean[col].str.strip()

    # Convert Date column into datetime format
    df_clean["Date"] = pd.to_datetime(
        df_clean["Date"],
        format="%m-%d-%y",
        errors="coerce"
    )

    return df_clean
