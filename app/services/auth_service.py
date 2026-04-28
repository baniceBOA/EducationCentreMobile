import requests
from app.services.storage_service import StorageService
from app.config import settings

class AuthService:
    def __init__(self):
        self.session = requests.Session()
        # Load minimal user info from secure storage
        self.current_user_email = StorageService.get('user_email')
        self.current_user = {"email": self.current_user_email} if self.current_user_email else None

    def is_authenticated(self) -> bool:
        # Session auth: check if we have user info stored locally
        # The actual session validity is handled by cookies in self.session
        return self.current_user is not None
    
    def login(self, email: str, password: str):
        """Login using session cookies (no JWT)."""
        try:
            response = self.session.post(
                f"{settings.API_BASE_URL}/login",
                json={"email": email, "password": password},
                timeout=10
            )

            if response.status_code != 200:
                self.logout()
                return False

            data = response.json()
            self._save_session(email)
            return data
        except requests.RequestException:
            return False
    
    def _save_session(self, email):
        """Internal helper to persist minimal user data."""
        self.current_user = {"email": email}
        self.current_user_email = email
        StorageService.save('user_email', email)

    def logout(self):
        """Wipes the local session."""
        self.current_user = None
        self.current_user_email = None
        StorageService.clear('user_email')
        # Clear session cookies
        self.session = requests.Session()

    def signup(self, email: str, password: str) -> bool:
        """Signup using session cookies."""
        try:
            response = self.session.post(
                f"{settings.API_BASE_URL}/signup",
                json={"email": email, "password": password},
                timeout=5
            )
            if response.status_code == 201:
                data = response.json()
                self._save_session(email)
                return True
            return False
        except requests.RequestException:
            return False

    def get_auth_header(self) -> dict:
        """Helper retained for compatibility, but session cookies handle auth."""
        return {}

