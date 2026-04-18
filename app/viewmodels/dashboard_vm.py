from kivy.event import EventDispatcher
from kivy.properties import ListProperty, BooleanProperty, StringProperty

class DashboardViewModel(EventDispatcher):
    modules = ListProperty([])
    is_loading = BooleanProperty(False)
    error_message = StringProperty("")

    def __init__(self, api_client, **kwargs):
        super().__init__(**kwargs)
        self.api_client = api_client

    def load_modules(self):
        self.is_loading = True
        self.error_message = ""
        
        # In production, use asynckivy here to prevent UI freeze
        data = self.api_client.get_all_modules()
        
        if not data and data != []:
            self.error_message = "Failed to connect to server."
        elif len(data) == 0:
            self.error_message = "No modules available yet."
            self.modules = []
        else:
            self.modules = data
        
        self.is_loading = False

from kivy.properties import BooleanProperty, StringProperty

class DashboardViewModel(EventDispatcher):
    is_loading = BooleanProperty(False)
    show_retry = BooleanProperty(False)
    error_message = StringProperty("")

    def load_modules(self):
        self.is_loading = True
        self.show_retry = False
        self.error_message = ""
        
        data = self.api_client.get_all_modules()
        
        if data is None:  # ApiClient returns None on 404/500/Timeout
            self.error_message = "Network error. Check your connection."
            self.show_retry = True
            self.is_loading = False
            return

        self.modules = data
        self.is_loading = False

from kivy.properties import BooleanProperty, StringProperty

class DashboardViewModel(EventDispatcher):
    is_offline = BooleanProperty(False)
    status_message = StringProperty("")
    
    def load_modules(self):
        self.is_loading = True
        self.is_offline = False
        
        # Try Network
        data = self.api_client.get_all_modules()
        
        if data is not None:
            # Success: Update Cache
            self.modules = data
            self.cache_service.save_to_disk(data)
            self.status_message = ""
        else:
            # Failure: Fallback to Cache
            self.modules = self.cache_service.load_from_disk()
            self.is_offline = True
            self.status_message = "Offline Mode: Showing cached data"
        
        self.is_loading = False