
import unittest

from app import app


class QuickBiteAPITest(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_health(self):
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)

    def test_food_list(self):
        response = self.client.get("/api/food")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertIn("foods", data)

    def test_restaurant_list(self):
        response = self.client.get("/api/restaurants")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertIn("restaurants", data)


if __name__ == "__main__":
    unittest.main()
