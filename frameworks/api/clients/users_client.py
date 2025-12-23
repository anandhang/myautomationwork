import requests
from typing import Dict, Any

class UsersClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.endpoint = f"{base_url}/api/users"

    def create_user(self, user_data: Dict[str, Any]) -> requests.Response:
        return requests.post(self.endpoint, json=user_data)

    def get_user(self, user_id: str) -> requests.Response:
        return requests.get(f"{self.endpoint}/{user_id}")

    def update_user(self, user_id: str, user_data: Dict[str, Any]) -> requests.Response:
        return requests.put(f"{self.endpoint}/{user_id}", json=user_data)

    def delete_user(self, user_id: str) -> requests.Response:
        return requests.delete(f"{self.endpoint}/{user_id}")
