
from flask import Blueprint, jsonify

from database import get_db_connection

restaurant_bp = Blueprint("restaurant", __name__)


@restaurant_bp.route("/restaurants", methods=["GET"])
def get_restaurants():
    connection = get_db_connection()

    restaurants = connection.execute(
        "SELECT * FROM restaurants ORDER BY name"
    ).fetchall()

    connection.close()

    return jsonify({
        "restaurants": [
            dict(restaurant) for restaurant in restaurants
        ]
    })


@restaurant_bp.route("/restaurants/<int:restaurant_id>", methods=["GET"])
def get_restaurant(restaurant_id):
    connection = get_db_connection()

    restaurant = connection.execute(
        "SELECT * FROM restaurants WHERE id = ?",
        (restaurant_id,)
    ).fetchone()

    if not restaurant:
        connection.close()
        return jsonify({"message": "Restaurant not found"}), 404

    foods = connection.execute(
        """
        SELECT * FROM food
        WHERE restaurant_id = ? AND available = 1
        """,
        (restaurant_id,)
    ).fetchall()

    connection.close()

    return jsonify({
        "restaurant": dict(restaurant),
        "foods": [dict(food) for food in foods]
    })
