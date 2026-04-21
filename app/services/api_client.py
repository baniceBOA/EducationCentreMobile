import requests
from json import JSONDecodeError
from app.config import settings
from app.models.module import Module
from app.services.storage_service import StorageService

class ApiClient:
    def __init__(self):
        self.base_url = settings.API_BASE_URL

    def _get_auth_headers(self):
        token = StorageService.get('auth_token')
        if token:
            return {'Authorization': f'Bearer {token}'}
        return {}

    def get_module(self, module_id: int):
        """
        Fetches a specific module. 
        Returns a Module object if successful, None otherwise.
        """
        url = f"{self.base_url}/modules/{module_id}"
        
        try:
            response = requests.get(url, timeout=10, headers=self._get_auth_headers())
            
            # Raise an exception for 4xx or 5xx status codes
            response.raise_for_status()
            
            # Attempt to parse JSON
            data = response.json()
            
            # Convert to our Data Processor model
            return Module.from_json(data)

        except (requests.exceptions.RequestException, JSONDecodeError, KeyError) as e:
            # In TDD, you might want to log this error
            print(f"API Error: {e}")
            return None

    def get_all_modules(self):
        """Fetches the list of all modules for the dashboard."""
        url = f"{self.base_url}/modules"
        try:
            response = requests.get(url, timeout=10, headers=self._get_auth_headers())
            response.raise_for_status()
            return response.json()
        except:
            return []
