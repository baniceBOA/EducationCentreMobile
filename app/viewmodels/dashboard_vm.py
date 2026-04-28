from kivy.event import EventDispatcher
from kivy.properties import (
    ListProperty, BooleanProperty, StringProperty, ObjectProperty
)
from app.services.api_client import ApiClient
from app.services.cache_service import CacheService
from app.models.module import Module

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
        self.cache_service = CacheService()  # Initialize this!

    def load_modules(self):
        self.is_loading = True
        self.error_message = ""
        self.show_retry = False
        self.is_offline = False
        self.status_message = ""
        
        data = self.api_client.fetch_courses()
        
        if data is None:
            # Network failure – try loading from cache
            cached = self.cache_service.load_from_disk()
            if cached:
                self.modules = cached
                self.is_offline = True
                self.status_message = "Viewing offline data"
                self.error_message = ""
                self.show_retry = False
            else:
                self.error_message = "Network error. Check your connection."
                self.show_retry = True
                self.modules = []
        elif len(data) == 0:
            self.error_message = "No modules available yet."
            self.modules = []
        else:
            self.modules = [Module.from_json(m) for m in data]
            self.cache_service.save_to_disk([m.__dict__ for m in self.modules])
            self.error_message = ""
        
        self.is_loading = False

