import json
from datetime import datetime

class LoggingService:
    def __init__(self, log_file="audit.log"):
        self.log_file = log_file

    def emit(self, event_type: str, data: dict):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event": event_type,
            "data": data
        }
        with open(self.log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
        print(f"[AUDIT] {entry}")
