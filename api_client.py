# api_client.py
import os
import requests

class ApiClient:
    def __init__(self):
        # The client's base URL is configured via an environment variable.
        self.base_url = os.getenv("API_BASE_URL")
        if not self.base_url:
            raise ValueError("API_BASE_URL environment variable not set.")

    def get_user_city(self, user_id: int) -> str:
        """
        Fetches user data and returns their city.
        Contains a BUG: It tries to access response['profile']['city'],
        but the correct path is response['address']['city'].
        This will cause a KeyError.
        """
        try:
            response = requests.get(f"{self.base_url}/users/{user_id}")
            response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
            user_data = response.json()

            # BUG IS HERE: Accessing a non-existent key path
            city = user_data['profile']['city']
            return city

        except requests.exceptions.RequestException as e:
            print(f"API request failed: {e}")
            return "API Error"