import requests
from app.services.storage_service import StorageService
from app.config import settings

class AuthService:
    def __init__(self):
        # Load token and user from secure storage
        self.token = StorageService.get('auth_token')
        self.current_user_email = StorageService.get('user_email')
        self.current_user = {"email": self.current_user_email} if self.current_user_email else None

    def is_authenticated(self) -> bool:
        return self.token is not None

    def login(self, email, password) -> bool:
        try:
            response = requests.post(
                f"{settings.API_BASE_URL}/login",
                json={"email": email, "password": password},
                timeout=5
            )
            if response.status_code == 200:
                data = response.json()
                self._save_session(data.get("token"), email)
                return True
            return False
        except requests.RequestException:
            return False

    def _save_session(self, token, email):
        """Internal helper to persist data."""
        self.token = token
        self.current_user = {"email": email}
        self.current_user_email = email
        StorageService.save('auth_token', token)
        StorageService.save('user_email', email)

    def logout(self):
        """Wipes the local session."""
        self.token = None
        self.current_user = None
        self.current_user_email = None
        StorageService.clear('auth_token')
        StorageService.clear('user_email')

    def signup(self, email: str, password: str) -> bool:
        try:
            response = requests.post(
                f"{settings.API_BASE_URL}/signup",
                json={"email": email, "password": password},
                timeout=5
            )
            if response.status_code == 201:
                data = response.json()
                self._save_session(data.get("token"), email)
                return True
            return False
        except requests.RequestException:
            return False

    def get_auth_header(self) -> dict:
        """Helper for ApiClient to make authorized requests."""
        if self.token:
            return {"Authorization": f"Bearer {self.token}"}
        return {}




   
    