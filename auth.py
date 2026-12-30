
import hashlib
import secrets
import hmac

from database import connect_database, create_tables


def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        200000
    )

    return salt + ":" + password_hash.hex()


def verify_password(password, stored_hash):
    try:
        salt, original_hash = stored_hash.split(":")

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt),
            200000
        ).hex()

        return hmac.compare_digest(new_hash, original_hash)

    except (ValueError, TypeError):
        return False


# Convert old email-based accounts into usernames.
# Existing student IDs and study records are preserved.
def migrate_old_accounts():
    connection = connect_database()

    try:
        students = connection.execute(
            "SELECT id, name, email FROM students"
        ).fetchall()

        for student in students:
            old_email = student["email"]

            if "@" in old_email:
                username = old_email.split("@")[0].lower()

                existing = connection.execute(
                    "SELECT id FROM students WHERE email = ?",
                    (username,)
                ).fetchone()

                if existing and existing["id"] != student["id"]:
                    username = f"{username}_{student['id']}"

                connection.execute(
                    """
                    UPDATE students
                    SET name = ?, email = ?
                    WHERE id = ?
                    """,
                    (username, username, student["id"])
                )

        connection.commit()

    finally:
        connection.close()


def register_student(username, password):

    username = username.strip().lower()

    if not username or not password:
        return False, "Please fill in all fields."

    if len(username) < 3:
        return False, "Username must have at least 3 characters."

    if len(password) < 8:
        return False, "Password must have at least 8 characters."

    create_tables()
    migrate_old_accounts()

    connection = connect_database()

    try:
        connection.execute(
            """
            INSERT INTO students (name, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (username, username, hash_password(password))
        )

        connection.commit()

        return True, "Account created successfully!"

    except Exception as error:
        if "UNIQUE constraint failed" in str(error):
            return False, "Username already exists. Try another one."

        return False, "Registration failed. Please try again."

    finally:
        connection.close()


def login_student(username, password):

    username = username.strip().lower()

    migrate_old_accounts()

    connection = connect_database()

    try:
        student = connection.execute(
            """
            SELECT id, name, email, password_hash
            FROM students
            WHERE email = ?
            """,
            (username,)
        ).fetchone()

        if student and verify_password(
            password,
            student["password_hash"]
        ):
            return {
                "id": student["id"],
                "name": student["name"],
                "username": student["email"]
            }

        return None

    finally:
        connection.close()
