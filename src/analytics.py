import pandas as pd


def total_study_minutes_by_subject(data):
    return (
        data.groupby("subject")["duration_minutes"]
        .sum()
        .sort_values(ascending=False)
    )


def weekly_study_hours(data):
    weekly_data = data.copy()

    weekly_data["study_date"] = pd.to_datetime(
        weekly_data["study_date"]
    )

    weekly_data["week"] = (
        weekly_data["study_date"].dt.to_period("W").astype(str)
    )

    weekly_data["study_hours"] = (
        weekly_data["duration_minutes"] / 60
    )

    return weekly_data.groupby("week")["study_hours"].sum()


def calculate_cramming_index(data):
    if data.empty:
        return 0

    dates = pd.to_datetime(data["study_date"])
    latest_date = dates.max()

    recent_data = data[
        dates >= latest_date - pd.Timedelta(days=6)
    ].copy()

    if recent_data.empty:
        return 0

    recent_data["study_hours"] = (
        recent_data["duration_minutes"] / 60
    )

    total_hours = recent_data["study_hours"].sum()

    if total_hours == 0:
        return 0

    final_two_days = recent_data[
        pd.to_datetime(recent_data["study_date"])
        >= latest_date - pd.Timedelta(days=1)
    ]

    last_two_hours = final_two_days["study_hours"].sum()

    return round((last_two_hours / total_hours) * 100, 2)


def study_marks_relationship(study_data, marks_data):
    study_hours = (
        study_data.groupby("subject")["duration_minutes"].sum()
        / 60
    )

    result = pd.DataFrame({
        "subject": study_hours.index,
        "study_hours": study_hours.values
    })

    result = result.merge(marks_data, on="subject", how="inner")

    return result


def calculate_readiness(study_data, marks_data):
    study_hours = (
        study_data.groupby("subject")["duration_minutes"].sum() / 60
    )

    result = marks_data.copy()

    result["study_hours"] = (
        result["subject"].map(study_hours).fillna(0)
    )

    maximum_hours = max(result["study_hours"].max(), 1)

    result["study_score"] = (
        result["study_hours"] / maximum_hours
    ) * 100

    result["readiness_score"] = (
        result["marks"] * 0.7 +
        result["study_score"] * 0.3
    ).round(2)

    result["readiness_level"] = result["readiness_score"].apply(
        lambda score:
        "Ready" if score >= 80
        else "Getting There" if score >= 60
        else "Needs More Preparation"
    )

    return result


def study_spacing_summary(data):
    if data.empty:
        return pd.DataFrame(
            columns=["subject", "study_days", "total_sessions"]
        )

    return (
        data.groupby("subject")
        .agg(
            study_days=("study_date", "nunique"),
            total_sessions=("subject", "count")
        )
        .reset_index()
    )
