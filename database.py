
import sqlite3
from pathlib import Path


PROJECT_FOLDER = Path(__file__).resolve().parent
DATABASE_FILE = PROJECT_FOLDER / "studyspark.db"


def connect_database():
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    connection = connect_database()

    try:
        cursor = connection.cursor()

        # Student accounts
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)

        # Individual study sessions
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS study_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject TEXT NOT NULL,
                study_date TEXT NOT NULL,
                duration_minutes INTEGER NOT NULL,
                focus_level INTEGER NOT NULL,
                distractions INTEGER NOT NULL,
                FOREIGN KEY (student_id)
                    REFERENCES students(id)
            )
        """)

        # Individual subject marks
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS marks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject TEXT NOT NULL,
                marks REAL NOT NULL,
                credits INTEGER,
                FOREIGN KEY (student_id)
                    REFERENCES students(id),
                UNIQUE(student_id, subject)
            )
        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
    print("StudySpark database created successfully!")
