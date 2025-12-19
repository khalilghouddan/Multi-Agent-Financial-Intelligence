from typing import Any, Dict
import json
import os
from src.adk.memory import Memory

class SessionMemory(Memory):
    def __init__(self):
        self._storage = {}

    def get(self, key: str) -> Any:
        return self._storage.get(key)

    def set(self, key: str, value: Any) -> None:
        self._storage[key] = value

    def clear(self) -> None:
        self._storage.clear()

class UserMemory(Memory):
    def __init__(self, user_id: str, storage_file: str = "user_memory.json"):
        self.user_id = user_id
        self.storage_file = storage_file
        self._load()

    def _load(self):
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    self._all_data = json.load(f)
            except:
                self._all_data = {}
        else:
            self._all_data = {}
        
        self._user_data = self._all_data.get(self.user_id, {})

    def _save(self):
        self._all_data[self.user_id] = self._user_data
        with open(self.storage_file, 'w') as f:
            json.dump(self._all_data, f, indent=4)

    def get(self, key: str) -> Any:
        return self._user_data.get(key)
    
    def set(self, key: str, value: Any) -> None:
        self._user_data[key] = value
        self._save()

    def clear(self) -> None:
        self._user_data = {}
        self._save()

class AppMemory(Memory):
    def __init__(self):
        # Static configuration
        self._config = {
            "supported_indices": ["S&P 500", "NASDAQ", "CAC 40", "DAX"],
            "timeframes": ["short", "medium", "long"],
            "version": "1.0.0"
        }

    def get(self, key: str) -> Any:
        return self._config.get(key)

    def set(self, key: str, value: Any) -> None:
        # App memory is read-only for now in this context
        pass

    def clear(self) -> None:
        pass
