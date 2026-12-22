
from flask import Blueprint, request, jsonify

from database import get_db_connection
from routes.auth import get_current_user

orders_bp = Blueprint("orders", __name__)

DELIVERY_FEE = 30


@orders_bp.route("/orders", methods=["POST"])
def place_order():
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    data = request.get_json(silent=True) or {}

    address = data.get("address", "").strip()
    phone = data.get("phone", "").strip()

    if not address or not phone:
        return jsonify({
            "message": "Delivery address and phone are required"
        }), 400

    connection = get_db_connection()

    try:
        connection.execute("BEGIN")

        items = connection.execute(
            """
            SELECT
                food.id,
                food.name,
                food.price,
                carts.quantity
            FROM carts
            JOIN food ON carts.food_id = food.id
            WHERE carts.user_id = ? AND food.available = 1
            """,
            (user["id"],)
        ).fetchall()

        if not items:
            connection.rollback()
            return jsonify({"message": "Your cart is empty"}), 400

        subtotal = sum(
            item["price"] * item["quantity"]
            for item in items
        )

        total = subtotal + DELIVERY_FEE

        cursor = connection.execute(
            """
            INSERT INTO orders (user_id, total, address, phone)
            VALUES (?, ?, ?, ?)
            """,
            (user["id"], total, address, phone)
        )

        order_id = cursor.lastrowid

        for item in items:
            connection.execute(
                """
                INSERT INTO order_items
                (order_id, food_id, food_name, price, quantity)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    order_id,
                    item["id"],
                    item["name"],
                    item["price"],
                    item["quantity"]
                )
            )

        connection.execute(
            "DELETE FROM carts WHERE user_id = ?",
            (user["id"],)
        )

        connection.commit()

        return jsonify({
            "message": "Order placed successfully",
            "order_id": order_id,
            "total": total,
            "status": "Order Placed"
        }), 201

    except Exception:
        connection.rollback()
        return jsonify({"message": "Unable to place order"}), 500

    finally:
        connection.close()


@orders_bp.route("/orders", methods=["GET"])
def get_orders():
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    connection = get_db_connection()

    orders = connection.execute(
        """
        SELECT * FROM orders
        WHERE user_id = ?
        ORDER BY created_at DESC
        """,
        (user["id"],)
    ).fetchall()

    result = []

    for order in orders:
        order_data = dict(order)

        items = connection.execute(
            """
            SELECT * FROM order_items
            WHERE order_id = ?
            """,
            (order["id"],)
        ).fetchall()

        order_data["items"] = [
            dict(item) for item in items
        ]

        result.append(order_data)

    connection.close()

    return jsonify({"orders": result})


@orders_bp.route("/orders/<int:order_id>", methods=["GET"])
def track_order(order_id):
    user = get_current_user()

    if not user:
        return jsonify({"message": "Please login"}), 401

    connection = get_db_connection()

    order = connection.execute(
        """
        SELECT * FROM orders
        WHERE id = ? AND user_id = ?
        """,
        (order_id, user["id"])
    ).fetchone()

    if not order:
        connection.close()
        return jsonify({"message": "Order not found"}), 404

    items = connection.execute(
        "SELECT * FROM order_items WHERE order_id = ?",
        (order_id,)
    ).fetchall()

    connection.close()

    return jsonify({
        "order": dict(order),
        "items": [dict(item) for item in items]
    })
