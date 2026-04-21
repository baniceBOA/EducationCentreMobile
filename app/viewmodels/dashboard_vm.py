from kivy.event import EventDispatcher
from kivy.properties import (
    ListProperty, BooleanProperty, StringProperty, ObjectProperty
)
from app.services.api_client import ApiClient
from app.services.cache_service import CacheService

class DashboardViewModel(EventDispatcher):
    modules = ListProperty([])
    api_client = ObjectProperty(None)
    is_loading = BooleanProperty(False)
    show_retry = BooleanProperty(False)
    error_message = StringProperty("")
    is_offline = BooleanProperty(False)
    status_message = StringProperty("")

    def __init__(self, api_client=None, **kwargs):
        super().__init__(**kwargs)
        self.api_client = api_client or ApiClient()
        self.cache_service = CacheService() # Initialize this!

    def load_modules(self):
        self.is_loading = True
        self.error_message = ""
        self.show_retry = False
        self.is_offline = False
        self.status_message = ""
        
        data = self.api_client.get_all_modules()
        
        if data is None:
            self.error_message = "Network error. Check your connection."
            self.show_retry = True
        elif len(data) == 0:
            self.error_message = "No modules available yet."
            self.modules = []
        else:
            self.modules = [Module.from_json(m) for m in data]
        
        self.is_loading = False
