# test_api_client.py
import unittest
from api_client import ApiClient

class TestApiClient(unittest.TestCase):

    def test_get_user_city_integration(self):
        """
        This is an integration test that makes a real network call.
        It will fail with a KeyError because of the bug in ApiClient.
        """
        client = ApiClient()
        # We expect the city for user 1 to be "Gwenborough"
        city = client.get_user_city(1)
        self.assertEqual(city, "Gwenborough")

if __name__ == '__main__':
    unittest.main()