import logging
import json
import uuid
from datetime import datetime

RUN_ID = str(uuid.uuid4())

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "event": record.msg if isinstance(record.msg, str) else "log_event",
            "run_id": RUN_ID,
            "details": record.args if record.args else {}
        }
        return json.dumps(log_entry, ensure_ascii=False)

def setup_logger():
    logger = logging.getLogger("pipeline")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger  # prevent duplicate handlers

    handler = logging.FileHandler("logs/pipeline.json", encoding="utf-8")
    handler.setFormatter(JsonFormatter())

    console = logging.StreamHandler()
    console.setFormatter(JsonFormatter())

    logger.addHandler(handler)
    logger.addHandler(console)

    return logger
