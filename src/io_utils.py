from pathlib import Path
import pandas as pd


PROJECT_FOLDER = Path(__file__).resolve().parent.parent
RAW_FOLDER = PROJECT_FOLDER / "data" / "raw"
PROCESSED_FOLDER = PROJECT_FOLDER / "data" / "processed"


def load_study_logs():
    file_path = RAW_FOLDER / "study_logs.csv"

    if not file_path.exists():
        raise FileNotFoundError("study_logs.csv was not found.")

    data = pd.read_csv(file_path, encoding="utf-8-sig")

    data.columns = (
        data.columns.astype(str)
        .str.replace("\ufeff", "", regex=False)
        .str.strip()
        .str.lower()
    )

    return data


def load_marks():
    file_path = RAW_FOLDER / "marks.csv"

    if not file_path.exists():
        raise FileNotFoundError("marks.csv was not found.")

    data = pd.read_csv(file_path, encoding="utf-8-sig")

    data.columns = (
        data.columns.astype(str)
        .str.replace("\ufeff", "", regex=False)
        .str.strip()
        .str.lower()
    )

    return data


def save_processed_data(data, filename):
    PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

    file_path = PROCESSED_FOLDER / filename

    data.to_csv(file_path, index=False)

    return file_path
