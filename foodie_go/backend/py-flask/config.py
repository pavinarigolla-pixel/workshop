
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_DIR = os.path.join(BASE_DIR, "database")
DATABASE_PATH = os.path.join(DATABASE_DIR, "food_delivery.db")

class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "change-this-secret-before-deployment"
    )

    DATABASE = DATABASE_PATH

    JSON_SORT_KEYS = False
