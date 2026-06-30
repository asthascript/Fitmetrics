import pandas as pd


def clean_data(df):
    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Reset index
    df.reset_index(drop=True, inplace=True)

    return df