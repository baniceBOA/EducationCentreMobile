import requests
from kivy.config import ConfigParser
from app.config import settings

class AuthService:
    def __init__(self):
        self.config = ConfigParser()
        # Initialize the 'auth.ini' file in the app's data folder
        self.config.read('auth.ini')
        if not self.config.has_section('auth'):
            self.config.add_section('auth')
        
        # Load token and user from disk if they exist
        self.token = self.config.getdefault('auth', 'token', None)
        self.current_user_email = self.config.getdefault('auth', 'email', None)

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
        self.current_user_email = email
        self.config.set('auth', 'token', token)
        self.config.set('auth', 'email', email)
        self.config.write()

    def logout(self):
        """Wipes the local session."""
        self.token = None
        self.current_user_email = None
        self.config.set('auth', 'token', '')
        self.config.set('auth', 'email', '')
        self.config.write()

    def get_auth_header(self) -> dict:
        """Helper for ApiClient to make authorized requests."""
        if self.token:
            return {"Authorization": f"Bearer {self.token}"}
        return {}


from app.services.storage_service import StorageService

class AuthService:
    def __init__(self):
        self.token = StorageService.get("jwt_token")
        self.user_email = StorageService.get("user_email")

    def _save_session(self, token, email):
        self.token = token
        StorageService.save("jwt_token", token)
        StorageService.save("user_email", email)
    