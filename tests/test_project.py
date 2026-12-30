
import pandas as pd

from src.models import StudySession, create_study_tracker
from src.cleaning import clean_study_logs, clean_marks
from src.analytics import (
    total_study_minutes_by_subject,
    calculate_cramming_index,
    calculate_readiness
)


def test_focus_label():
    session = StudySession(
        "Python", pd.Timestamp("2026-12-20").date(),
        90, 9, 1
    )

    assert session.focus_label() == "Excellent"


def test_study_tracker():
    tracker = create_study_tracker("Python", 5)

    assert tracker(2) == 3
    assert tracker(1) == 2


def test_clean_study_logs():
    data = pd.DataFrame({
        "subject": ["Python", "Java"],
        "study_date": ["2026-12-20", "2026-12-21"],
        "duration_minutes": [90, 120],
        "focus_level": [8, 9],
        "distractions": [2, 1]
    })

    result = clean_study_logs(data)

    assert len(result) == 2


def test_clean_marks():
    data = pd.DataFrame({
        "subject": ["Python", "Java"],
        "marks": [85, 90]
    })

    result = clean_marks(data)

    assert len(result) == 2


def test_total_study_minutes():
    data = pd.DataFrame({
        "subject": ["Python", "Python", "Java"],
        "duration_minutes": [60, 30, 120]
    })

    result = total_study_minutes_by_subject(data)

    assert result["Python"] == 90
    assert result["Java"] == 120


def test_cramming_index():
    data = pd.DataFrame({
        "study_date": ["2026-12-20", "2026-12-25"],
        "duration_minutes": [60, 60]
    })

    result = calculate_cramming_index(data)

    assert result == 50


def test_readiness():
    study_data = pd.DataFrame({
        "subject": ["Python"],
        "duration_minutes": [120]
    })

    marks_data = pd.DataFrame({
        "subject": ["Python"],
        "marks": [90]
    })

    result = calculate_readiness(study_data, marks_data)

    assert result.iloc[0]["readiness_score"] == 90
