from kivy.config import ConfigParser
from configparser import NoOptionError
import os

class PersistenceService:
    _config = None

    @classmethod
    def _get_config(cls):
        if cls._config is None:
            cls._config = ConfigParser()
            cls._config.read('progress.ini')
            if not cls._config.has_section('module_progress'):
                cls._config.add_section('module_progress')
        return cls._config

    @classmethod
    def save_progress(cls, module_id, step_index):
        config = cls._get_config()
        config.set('module_progress', str(module_id), str(step_index))
        with open('progress.ini', 'w') as f:
            config.write(f)

    @classmethod
    def get_last_step(cls, module_id):
        config = cls._get_config()
        try:
            return int(config.get('module_progress', str(module_id)))
        except (NoOptionError, ValueError):
            return 0

    @classmethod
    def clear_cache(cls):
        """Clear in-memory config cache (useful for tests)."""
        cls._config = None

