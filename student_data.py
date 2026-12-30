
import pandas as pd

from database import connect_database


# Save a new study session
def add_study_session(
    student_id,
    subject,
    study_date,
    duration_minutes,
    focus_level,
    distractions
):
    connection = connect_database()

    try:
        connection.execute(
            """
            INSERT INTO study_sessions
            (student_id, subject, study_date,
             duration_minutes, focus_level, distractions)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                student_id,
                subject.strip(),
                str(study_date),
                duration_minutes,
                focus_level,
                distractions
            )
        )

        connection.commit()
        return True

    finally:
        connection.close()


# Save or update subject marks
def save_student_mark(student_id, subject, marks, credits):
    connection = connect_database()

    try:
        connection.execute(
            """
            INSERT INTO marks (student_id, subject, marks, credits)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(student_id, subject)
            DO UPDATE SET
                marks = excluded.marks,
                credits = excluded.credits
            """,
            (student_id, subject.strip(), marks, credits)
        )

        connection.commit()
        return True

    finally:
        connection.close()


# Get one student's study records
def get_student_study_logs(student_id):
    connection = connect_database()

    try:
        data = pd.read_sql_query(
            """
            SELECT subject, study_date, duration_minutes,
                   focus_level, distractions
            FROM study_sessions
            WHERE student_id = ?
            ORDER BY study_date
            """,
            connection,
            params=(student_id,)
        )

        return data

    finally:
        connection.close()


# Get one student's marks
def get_student_marks(student_id):
    connection = connect_database()

    try:
        data = pd.read_sql_query(
            """
            SELECT subject, marks, credits
            FROM marks
            WHERE student_id = ?
            ORDER BY subject
            """,
            connection,
            params=(student_id,)
        )

        return data

    finally:
        connection.close()
