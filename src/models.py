
from dataclasses import dataclass
from datetime import date


@dataclass
class StudySession:
    subject: str
    study_date: date
    duration_minutes: int
    focus_level: int
    distractions: int

    def focus_label(self):
        if self.focus_level >= 8:
            return "Excellent"
        elif self.focus_level >= 5:
            return "Moderate"
        else:
            return "Low"


def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Running {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


def create_study_tracker(subject, target_hours):
    studied_hours = 0

    def add_session(hours):
        nonlocal studied_hours
        studied_hours += hours

        remaining = max(0, target_hours - studied_hours)

        return remaining

    return add_session
