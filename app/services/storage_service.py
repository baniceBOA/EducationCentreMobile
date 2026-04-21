from kivy.utils import platform

class StorageService:
    _editor = None
    _shared_prefs = None
    _local_cache = {} # Desktop fallback

    @classmethod
    def _get_config(cls):
        if platform == 'android':
            from jnius import autoclass, cast
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            Context = autoclass('android.content.Context')
            current_activity = PythonActivity.mActivity
            
            if cls._shared_prefs is None:
                # 'auth_prefs' is the name of the XML file on Android
                cls._shared_prefs = current_activity.getSharedPreferences(
                    "auth_prefs", Context.MODE_PRIVATE
                )
            return cls._shared_prefs
        return None

    @classmethod
    def save(cls, key, value):
        prefs = cls._get_config()
        if platform == 'android':
            editor = prefs.edit()
            editor.putString(key, str(value))
            editor.apply() # Async save for better performance
        else:
            cls._local_cache[key] = value

    @classmethod
    def get(cls, key, default=None):
        prefs = cls._get_config()
        if platform == 'android':
            return prefs.getString(key, default)
        return cls._local_cache.get(key, default)
    
    @classmethod
    def clear(cls, key):
        prefs = cls._get_config()
        if platform == 'android':
            editor = prefs.edit()
            editor.remove(key)
            editor.apply()
        else:
            cls._local_cache.pop(key, None)
