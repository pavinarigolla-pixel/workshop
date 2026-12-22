
from flask import Blueprint, request, jsonify

from database import get_db_connection

food_bp = Blueprint("food", __name__)


@food_bp.route("/food", methods=["GET"])
def get_food():
    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()

    connection = get_db_connection()

    query = """
        SELECT food.*, restaurants.name AS restaurant_name
        FROM food
        LEFT JOIN restaurants
        ON food.restaurant_id = restaurants.id
        WHERE food.available = 1
    """

    parameters = []

    if search:
        query += " AND food.name LIKE ?"
        parameters.append(f"%{search}%")

    if category:
        query += " AND food.category = ?"
        parameters.append(category)

    query += " ORDER BY food.name"

    foods = connection.execute(
        query, parameters
    ).fetchall()

    connection.close()

    return jsonify({
        "foods": [dict(food) for food in foods]
    })


@food_bp.route("/food/<int:food_id>", methods=["GET"])
def get_food_details(food_id):
    connection = get_db_connection()

    food = connection.execute(
        """
        SELECT * FROM food
        WHERE id = ? AND available = 1
        """,
        (food_id,)
    ).fetchone()

    connection.close()

    if not food:
        return jsonify({"message": "Food not found"}), 404

    return jsonify({"food": dict(food)})
