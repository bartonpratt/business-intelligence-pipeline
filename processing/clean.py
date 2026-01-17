import pandas as pd
from logs.logger_utils import setup_logger

logger = setup_logger()

# =========================
# CLEAN DATA FUNCTION
# =========================

def clean_data(df):
    required_columns = ["department","region","revenue","leads","sales","transactions"]
    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        logger.error(f"Missing required columns: {missing_cols}")
        raise ValueError("Required columns missing from dataset")

    original_len = len(df)

    # Remove duplicates
    df = df.drop_duplicates()

    # Standardize text columns
    df["department"] = df["department"].str.upper().str.strip()
    df["region"] = df["region"].str.title().str.strip()

    # Handle missing numeric values
    numeric_cols = ["leads","sales","transactions","revenue"]
    dropped_rows = df[numeric_cols].isna().any(axis=1).sum()
    df = df.dropna(subset=numeric_cols)
    logger.info(f"Dropped {dropped_rows} rows due to missing numeric values")

    # Convert numeric types
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric)

    # Convert date columns
    if "hire_date" in df.columns:
        df["hire_date"] = pd.to_datetime(df["hire_date"])

    logger.info(f"Data cleaned. {len(df)} rows remaining from {original_len}")
    return df

