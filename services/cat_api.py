import os

import requests

from dotenv import load_dotenv

load_dotenv()

class CatAPIService:
    def __init__(self, base_url):
        self.base_url = os.getenv('CAT_API_BASE_URL')

    def is_breed_exists(self, name: str) -> bool:
        request = requests.get(f'{self.base_url}/breeds/search?q={name}')
        return request.status_code == 200

def create_cat_api_service() -> CatAPIService:
    base_url = os.getenv('CAT_API_BASE_URL')
    if not base_url:
        raise ValueError("CAT_API_BASE_URL environment variable is not set")
    return CatAPIService(base_url)