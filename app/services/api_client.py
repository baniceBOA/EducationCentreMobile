import requests
from json import JSONDecodeError
from app.config import settings
from app.models.module import Module
from app.models.step import Step
from app.services.storage_service import StorageService

class ApiClient:
    def __init__(self):
        self.base_url = settings.API_BASE_URL
        self.session = requests.Session()

    def _get_auth_headers(self):
        token = StorageService.get('auth_token')
        if token:
            return {'Authorization': f'Bearer {token}'}
        return {}

    def _get(self, url, timeout=10):
        """
        Private GET helper that:
        - Handles timeouts
        - Returns None on 404
        - Catches JSON decode errors
        """
        try:
            response = self.session.get(
                url,
                timeout=timeout,
                headers=self._get_auth_headers()
            )
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return response.json()
        except (requests.exceptions.RequestException, JSONDecodeError):
            return None

    def _post(self, url, json_data=None, timeout=10):
        """Private POST helper with similar error handling."""
        try:
            response = self.session.post(
                url,
                json=json_data,
                timeout=timeout,
                headers=self._get_auth_headers()
            )
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return response.json()
        except (requests.exceptions.RequestException, JSONDecodeError):
            return None

    # Mobile API methods (paths must be relative to base_url)

    def fetch_courses(self):
        """Fetches the list of courses."""
        url = f"{self.base_url}/courses"
        return self._get(url)

    def fetch_modules(self, course_id: int):
        """Fetches modules for a specific course."""
        url = f"{self.base_url}/courses/{course_id}/modules"
        return self._get(url)

    def fetch_steps(self, module_id: int):
        """Fetches steps for a specific module."""
        url = f"{self.base_url}/modules/{module_id}/steps"
        data = self._get(url)
        if data is None:
            return None
        return [Step.from_json(s) for s in data]

    def fetch_module_progress(self, module_id: int):
        """Fetches progress for a specific module."""
        url = f"{self.base_url}/modules/{module_id}/progress"
        return self._get(url)

    def submit_step(self, step_id: int, answer):
        """Submits an answer for a specific step."""
        url = f"{self.base_url}/steps/{step_id}/submit"
        return self._post(url, json_data={"answer": answer})

    # Legacy methods removed – mobile app now uses only /api/mobile/*

