
from flask import Blueprint, request, jsonify

from models import (
    create_user,
    verify_user,
    create_session,
    get_user_from_token,
    delete_session
)

auth_bp = Blueprint("auth", __name__)


def get_current_user():
    authorization = request.headers.get("Authorization", "")

    if not authorization.startswith("Bearer "):
        return None

    token = authorization.split(" ", 1)[1]

    return get_user_from_token(token)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "")

    if not name or not email or not password:
        return jsonify({
            "message": "All fields are required"
        }), 400

    if len(password) < 8:
        return jsonify({
            "message": "Password must be at least 8 characters"
        }), 400

    user_id = create_user(name, email, password)

    if user_id is None:
        return jsonify({
            "message": "Email is already registered"
        }), 409

    return jsonify({
        "message": "Registration successful",
        "user_id": user_id
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({
            "message": "Email and password are required"
        }), 400

    user = verify_user(email, password)

    if not user:
        return jsonify({
            "message": "Invalid email or password"
        }), 401

    token = create_session(user["id"])

    return jsonify({
        "message": "Login successful",
        "token": token,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"]
        }
    }), 200


@auth_bp.route("/logout", methods=["POST"])
def logout():
    authorization = request.headers.get("Authorization", "")

    if not authorization.startswith("Bearer "):
        return jsonify({"message": "Login required"}), 401

    token = authorization.split(" ", 1)[1]

    delete_session(token)

    return jsonify({
        "message": "Logout successful"
    })


@auth_bp.route("/me", methods=["GET"])
def profile():
    user = get_current_user()

    if not user:
        return jsonify({"message": "Unauthorized"}), 401

    return jsonify({"user": user})
