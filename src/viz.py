
import pandas as pd
import plotly.express as px

from src.analytics import calculate_readiness


PASTEL_COLORS = [
    "#B994D9",
    "#A8CDE9",
    "#F2B8D0",
    "#A9D8BE",
    "#F4D49A"
]


def finish_chart(figure, y_title):

    figure.update_layout(
        template="plotly_white",
        height=250,
        autosize=True,
        title_font=dict(size=16, color="#8968AC"),
        font=dict(
            family="Arial",
            size=11,
            color="#65596E"
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=35, r=35, t=45, b=35),
        showlegend=False
    )

    figure.update_yaxes(
        title=y_title,
        gridcolor="#EEE8F3",
        rangemode="tozero"
    )

    figure.update_xaxes(
        showgrid=False
    )

    return figure


def empty_chart(message):

    figure = px.scatter()

    figure.update_layout(
        height=180,
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        margin=dict(l=10, r=10, t=10, b=10),
        annotations=[
            dict(
                text=message,
                x=0.5,
                y=0.5,
                xref="paper",
                yref="paper",
                showarrow=False,
                font=dict(size=13, color="#8968AC")
            )
        ]
    )

    return figure


def study_hours_chart(data):

    if data.empty:
        return empty_chart("No study records available.")

    result = (
        data.groupby("subject")["duration_minutes"]
        .sum()
        .div(60)
        .reset_index()
    )

    result.columns = ["Subject", "Study Hours"]

    figure = px.bar(
        result,
        x="Subject",
        y="Study Hours",
        text="Study Hours",
        color="Subject",
        color_discrete_sequence=PASTEL_COLORS,
        title="Study Hours by Subject"
    )

    figure.update_traces(
        texttemplate="%{text:.1f} hrs",
        textposition="outside",
        cliponaxis=False
    )

    return finish_chart(figure, "Study Hours")


def marks_vs_study_chart(study_data, marks_data):

    if study_data.empty or marks_data.empty:
        return empty_chart("Add study sessions and marks to compare.")

    result = (
        study_data.groupby("subject")["duration_minutes"]
        .sum()
        .div(60)
        .reset_index()
    )

    result.columns = ["subject", "study_hours"]

    result = result.merge(
        marks_data,
        on="subject",
        how="inner"
    )

    if result.empty:
        return empty_chart("No matching subjects found.")

    figure = px.scatter(
        result,
        x="study_hours",
        y="marks",
        text="subject",
        color="subject",
        color_discrete_sequence=PASTEL_COLORS,
        title="Study Hours vs Marks"
    )

    figure.update_traces(
        textposition="top center",
        marker=dict(size=11)
    )

    return finish_chart(figure, "Marks")


def study_spacing_chart(data):

    if data.empty:
        return empty_chart("No study records available.")

    result = (
        data.groupby("subject")["study_date"]
        .nunique()
        .reset_index(name="Study Days")
    )

    figure = px.bar(
        result,
        x="subject",
        y="Study Days",
        text="Study Days",
        color="subject",
        color_discrete_sequence=PASTEL_COLORS,
        title="Study Consistency"
    )

    figure.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    return finish_chart(figure, "Number of Study Days")


def focus_chart(data):

    if data.empty:
        return empty_chart("No focus records available.")

    result = (
        data.groupby("subject")["focus_level"]
        .mean()
        .round(1)
        .reset_index()
    )

    figure = px.bar(
        result,
        x="subject",
        y="focus_level",
        text="focus_level",
        color="subject",
        color_discrete_sequence=PASTEL_COLORS,
        title="Average Focus by Subject"
    )

    figure.update_traces(
        texttemplate="%{text:.1f}/10",
        textposition="outside",
        cliponaxis=False
    )

    figure.update_yaxes(range=[0, 11])

    return finish_chart(figure, "Focus Level (out of 10)")


def weekly_planner_chart(data):

    if data.empty:
        return empty_chart("No weekly study records available.")

    weekly = data.copy()

    weekly["study_date"] = pd.to_datetime(
        weekly["study_date"]
    )

    weekly["Date"] = weekly["study_date"].dt.strftime("%d %b")

    result = (
        weekly.groupby("Date")["duration_minutes"]
        .sum()
        .div(60)
        .reset_index()
    )

    figure = px.bar(
        result,
        x="Date",
        y="duration_minutes",
        text="duration_minutes",
        color_discrete_sequence=["#B994D9"],
        title="Your Daily Study Activity"
    )

    figure.update_traces(
        texttemplate="%{text:.1f} hrs",
        textposition="outside",
        cliponaxis=False
    )

    return finish_chart(figure, "Study Hours")


def readiness_chart(study_data, marks_data):

    if marks_data.empty:
        return empty_chart("Enter marks to see exam readiness.")

    result = calculate_readiness(
        study_data,
        marks_data
    )

    figure = px.bar(
        result,
        x="subject",
        y="readiness_score",
        text="readiness_score",
        color="readiness_level",
        color_discrete_map={
            "Ready": "#A9D8BE",
            "Getting There": "#F4D49A",
            "Needs More Preparation": "#F2B8D0"
        },
        title="Exam Readiness by Subject"
    )

    figure.update_traces(
        texttemplate="%{text:.1f}",
        textposition="outside",
        cliponaxis=False
    )

    figure.update_yaxes(range=[0, 115])

    figure.update_layout(showlegend=True)

    return finish_chart(figure, "Readiness Score")
