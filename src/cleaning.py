import pandas as pd


def clean_study_logs(data):
    data = data.copy()

    required_columns = [
        "subject",
        "study_date",
        "duration_minutes",
        "focus_level",
        "distractions"
    ]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing column: {column}")

    data["subject"] = data["subject"].astype(str).str.strip()
    data["study_date"] = pd.to_datetime(
        data["study_date"], errors="coerce"
    )

    numeric_columns = [
        "duration_minutes",
        "focus_level",
        "distractions"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data = data.dropna(subset=required_columns)

    data = data[
        (data["duration_minutes"] > 0) &
        (data["focus_level"].between(1, 10)) &
        (data["distractions"] >= 0)
    ]

    return data.reset_index(drop=True)


def clean_marks(data):
    data = data.copy()

    required_columns = ["subject", "marks"]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing column: {column}")

    data["subject"] = data["subject"].astype(str).str.strip()
    data["marks"] = pd.to_numeric(
        data["marks"], errors="coerce"
    )

    data = data.dropna(subset=required_columns)

    data = data[
        (data["marks"] >= 0) &
        (data["marks"] <= 100)
    ]

    if "credits" in data.columns:
        data["credits"] = pd.to_numeric(
            data["credits"], errors="coerce"
        )

    return data.reset_index(drop=True)