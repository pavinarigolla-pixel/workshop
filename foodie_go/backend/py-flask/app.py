
from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from database import get_db_connection, init_db

from routes.auth import auth_bp
from routes.food import food_bp
from routes.restaurent import restaurant_bp
from routes.cart import cart_bp
from routes.orders import orders_bp
from routes.admin import admin_bp


app = Flask(__name__)
app.config.from_object(Config)

CORS(app)


# Initialize database
init_db()


# Register API routes
app.register_blueprint(auth_bp, url_prefix="/api")
app.register_blueprint(food_bp, url_prefix="/api")
app.register_blueprint(restaurant_bp, url_prefix="/api")
app.register_blueprint(cart_bp, url_prefix="/api")
app.register_blueprint(orders_bp, url_prefix="/api")
app.register_blueprint(admin_bp, url_prefix="/api")


# Add sample data
def seed_database():
    connection = get_db_connection()

    restaurant_count = connection.execute(
        "SELECT COUNT(*) FROM restaurants"
    ).fetchone()[0]

    if restaurant_count == 0:
        connection.executemany(
            """
            INSERT INTO restaurants
            (name, cuisine, rating, delivery_time, image)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    "Spicy Kitchen",
                    "Indian, Biryani",
                    4.5,
                    "25-35 min",
                    "images/restaurants/spicy-kitchen.jpg"
                ),
                (
                    "Pizza Palace",
                    "Pizza, Italian",
                    4.3,
                    "30-40 min",
                    "images/restaurants/pizza-palace.jpg"
                ),
                (
                    "Burger House",
                    "Burgers, Fast Food",
                    4.2,
                    "20-30 min",
                    "images/restaurants/burger-house.jpg"
                )
            ]
        )

    food_count = connection.execute(
        "SELECT COUNT(*) FROM food"
    ).fetchone()[0]

    if food_count == 0:
        connection.executemany(
            """
            INSERT INTO food
            (restaurant_id, name, category, description, price, image)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    3, "Chicken Burger", "Burger",
                    "Juicy chicken burger with fresh vegetables.",
                    149, "images/food/chicken-burger.jpg"
                ),
                (
                    2, "Cheese Pizza", "Pizza",
                    "Delicious pizza loaded with cheese.",
                    249, "images/food/cheese-pizza.jpg"
                ),
                (
                    3, "Veg Burger", "Burger",
                    "Crispy vegetable patty with tasty sauce.",
                    99, "images/food/veg-burger.jpg"
                ),
                (
                    1, "Chicken Biryani", "Biryani",
                    "Aromatic rice cooked with delicious spices.",
                    199, "images/food/chicken-biryani.jpg"
                ),
                (
                    3, "French Fries", "Snacks",
                    "Golden crispy potato fries.",
                    89, "images/food/french-fries.jpg"
                ),
                (
                    2, "Chocolate Cake", "Dessert",
                    "Soft chocolate cake with rich chocolate.",
                    129, "images/food/chocolate-cake.jpg"
                )
            ]
        )

    connection.commit()
    connection.close()


seed_database()


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to QuickBite API",
        "status": "Running"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "QuickBite"
    })


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "message": "API endpoint not found"
    }), 404


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
