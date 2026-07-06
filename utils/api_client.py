"""Reusable REST client so API tests share one consistent request layer."""
import requests

from utils.config import Config


class ApiClient:
    def __init__(self, base_url=None):
        self.base_url = base_url or Config.API_BASE_URL
        self.session = requests.Session()

    def get(self, path, **kwargs):
        return self.session.get(f"{self.base_url}{path}", timeout=10, **kwargs)

    def post(self, path, json=None, **kwargs):
        return self.session.post(f"{self.base_url}{path}", json=json, timeout=10, **kwargs)
