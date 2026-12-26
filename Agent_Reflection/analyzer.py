
import pandas as pd
import re


def analyze_dataset(df: pd.DataFrame) -> dict:
    required_columns = ["name", "email", "phone"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        return {"error": f"Missing required columns: {missing_columns}"}

    missing_values = (
        df[required_columns].isna().sum().to_dict()
    )

    # Human-readable row numbers start at 1
    duplicate_emails = int(
        df["email"].dropna().duplicated().sum()
    )

    duplicate_phones = int(
        df["phone"].dropna().duplicated().sum()
    )

    duplicate_records = int(df.duplicated().sum())

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    invalid_email_rows = []

    for index, email in df["email"].items():
        if pd.notna(email) and not re.match(
            email_pattern, str(email).strip()
        ):
            invalid_email_rows.append(index + 1)

    return {
        "total_records": len(df),
        "missing_values": missing_values,
        "duplicate_emails": duplicate_emails,
        "duplicate_phones": duplicate_phones,
        "duplicate_records": duplicate_records,
        "invalid_email_rows": invalid_email_rows,
        "invalid_email_count": len(invalid_email_rows),
    }
