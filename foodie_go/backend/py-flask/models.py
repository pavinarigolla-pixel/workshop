
import secrets
import sqlite3

from werkzeug.security import generate_password_hash, check_password_hash

from database import get_db_connection


def create_user(name, email, password):
    connection = get_db_connection()

    hashed_password = generate_password_hash(password)

    try:
        cursor = connection.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (?, ?, ?)
            """,
            (name, email.lower(), hashed_password)
        )

        connection.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        return None

    finally:
        connection.close()


def verify_user(email, password):
    connection = get_db_connection()

    user = connection.execute(
        "SELECT * FROM users WHERE email = ?",
        (email.lower(),)
    ).fetchone()

    connection.close()

    if user and check_password_hash(user["password"], password):
        return dict(user)

    return None


def create_session(user_id):
    token = secrets.token_urlsafe(32)

    connection = get_db_connection()

    connection.execute(
        "INSERT INTO sessions (token, user_id) VALUES (?, ?)",
        (token, user_id)
    )

    connection.commit()
    connection.close()

    return token


def get_user_from_token(token):
    if not token:
        return None

    connection = get_db_connection()

    user = connection.execute(
        """
        SELECT users.id, users.name, users.email
        FROM users
        JOIN sessions ON users.id = sessions.user_id
        WHERE sessions.token = ?
        """,
        (token,)
    ).fetchone()

    connection.close()

    return dict(user) if user else None


def delete_session(token):
    connection = get_db_connection()

    connection.execute(
        "DELETE FROM sessions WHERE token = ?",
        (token,)
    )

    connection.commit()
    connection.close()
