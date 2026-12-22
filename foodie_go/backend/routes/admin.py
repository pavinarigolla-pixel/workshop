
import os

from flask import Blueprint, request, jsonify

from database import get_db_connection

admin_bp = Blueprint("admin", __name__)


def is_admin():
    expected_key = os.environ.get("ADMIN_KEY")
    supplied_key = request.headers.get("X-Admin-Key")

    return bool(
        expected_key and supplied_key and supplied_key == expected_key
    )


@admin_bp.route("/admin/food", methods=["POST"])
def add_food():
    if not is_admin():
        return jsonify({"message": "Admin access denied"}), 403

    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    category = data.get("category", "").strip()
    description = data.get("description", "").strip()
    price = data.get("price")
    restaurant_id = data.get("restaurant_id")
    image = data.get("image", "").strip()

    if not name or not category or price is None:
        return jsonify({"message": "Required food details are missing"}), 400

    try:
        price = float(price)

        if price <= 0:
            raise ValueError()

    except (ValueError, TypeError):
        return jsonify({"message": "Invalid food price"}), 400

    connection = get_db_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO food
            (restaurant_id, name, category, description, price, image)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (restaurant_id, name, category, description, price, image)
        )

        connection.commit()

        return jsonify({
            "message": "Food added successfully",
            "food_id": cursor.lastrowid
        }), 201

    except Exception:
        connection.rollback()
        return jsonify({"message": "Unable to add food"}), 400

    finally:
        connection.close()


@admin_bp.route("/admin/orders/<int:order_id>/status", methods=["PUT"])
def update_order_status(order_id):
    if not is_admin():
        return jsonify({"message": "Admin access denied"}), 403

    data = request.get_json(silent=True) or {}
    status = data.get("status")

    allowed_statuses = [
        "Order Placed",
        "Preparing Food",
        "Out for Delivery",
        "Delivered",
        "Cancelled"
    ]

    if status not in allowed_statuses:
        return jsonify({"message": "Invalid order status"}), 400

    connection = get_db_connection()

    cursor = connection.execute(
        "UPDATE orders SET status = ? WHERE id = ?",
        (status, order_id)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        return jsonify({"message": "Order not found"}), 404

    return jsonify({
        "message": "Order status updated",
        "status": status
    })
