import json
import os
from datetime import datetime

class Checkpointer:
    def __init__(self, filepath="memory.json"):
        self.filepath = filepath
        self.memory = {}
        self._load()

    def _load(self):
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                try:
                    self.memory = json.load(f)
                except json.JSONDecodeError:
                    self.memory = {}
        else:
            self.memory = {}

    def save(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(self.memory, f, indent=4, ensure_ascii=False)

    def get(self, key, default=None):
        """
        Retrieve a value from memory.
        """
        return self.memory.get(key, default)

    def set(self, key, value):
        """
        Overwrite the value of a key.
        """
        self.memory[key] = value
        self.save()

    def append(self, key, value):
        """
        Append a value to a list under the given key.
        Creates a new list if the key doesn't exist.
        """
        if key not in self.memory:
            self.memory[key] = []
        self.memory[key].append(value)
        self.save()

    def append_run_log(self, topic: str, success: bool):
        """
        Append a run log entry with timestamp.
        """
        log_entry = {
            "topic": topic,
            "success": success,
            "timestamp": datetime.now().isoformat()
        }
        self.append("run_logs", log_entry)

    def get_latest(self, key):
        """
        Retrieve the latest appended value for a key.
        Returns None if no values exist.
        """
        values = self.memory.get(key, [])
        if not values:
            return None
        return values[-1]
