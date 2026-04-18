import json
import os

class CacheService:
    def __init__(self, filename="module_cache.json"):
        self.path = filename

    def save_to_disk(self, data):
        with open(self.path, 'w') as f:
            json.dump(data, f)

    def load_from_disk(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path, 'r') as f:
            return json.load(f)