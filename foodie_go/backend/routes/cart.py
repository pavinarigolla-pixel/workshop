
from flask import Blueprint, request, jsonify

from database import get_db_connection
from routes.auth import get_current_user

cart_bp = Blueprint("cart", __name__)


@cart_bp.route("/cart", methods=["GET"])
def get_cart():
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    connection = get_db_connection()

    items = connection.execute(
        """
        SELECT
            food.id,
            food.name,
            food.price,
            food.image,
            carts.quantity,
            food.price * carts.quantity AS subtotal
        FROM carts
        JOIN food ON carts.food_id = food.id
        WHERE carts.user_id = ? AND food.available = 1
        """,
        (user["id"],)
    ).fetchall()

    connection.close()

    cart_items = [dict(item) for item in items]
    subtotal = sum(item["subtotal"] for item in cart_items)

    return jsonify({
        "items": cart_items,
        "subtotal": subtotal,
        "delivery_fee": 30 if cart_items else 0,
        "total": subtotal + (30 if cart_items else 0)
    })


@cart_bp.route("/cart", methods=["POST"])
def add_to_cart():
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    data = request.get_json(silent=True) or {}

    food_id = data.get("food_id")
    quantity = data.get("quantity", 1)

    if not isinstance(food_id, int) or isinstance(food_id, bool):
        return jsonify({"message": "Valid food_id is required"}), 400

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
        return jsonify({"message": "Quantity must be a positive integer"}), 400

    connection = get_db_connection()

    food = connection.execute(
        "SELECT id FROM food WHERE id = ? AND available = 1",
        (food_id,)
    ).fetchone()

    if not food:
        connection.close()
        return jsonify({"message": "Food not found"}), 404

    connection.execute(
        """
        INSERT INTO carts (user_id, food_id, quantity)
        VALUES (?, ?, ?)
        ON CONFLICT(user_id, food_id)
        DO UPDATE SET quantity = quantity + excluded.quantity
        """,
        (user["id"], food_id, quantity)
    )

    connection.commit()
    connection.close()

    return jsonify({"message": "Food added to cart"}), 201


@cart_bp.route("/cart/<int:food_id>", methods=["PUT"])
def update_cart(food_id):
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    data = request.get_json(silent=True) or {}
    quantity = data.get("quantity")

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
        return jsonify({"message": "Quantity must be a positive integer"}), 400

    connection = get_db_connection()

    cursor = connection.execute(
        """
        UPDATE carts
        SET quantity = ?
        WHERE user_id = ? AND food_id = ?
        """,
        (quantity, user["id"], food_id)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"message": "Cart item not found"}), 404

    return jsonify({"message": "Cart updated"})


@cart_bp.route("/cart/<int:food_id>", methods=["DELETE"])
def remove_from_cart(food_id):
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM carts WHERE user_id = ? AND food_id = ?",
        (user["id"], food_id)
    )

    connection.commit()
    connection.close()

    return jsonify({"message": "Item removed from cart"})
