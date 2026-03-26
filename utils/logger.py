from datetime import datetime


class UILogger:
    def __init__(self, callback):
        self.callback = callback

    def log(self, message: str, level="INFO"):
        timestamp = datetime.now().strftime("%H:%M:%S")

        icons = {
            "INFO": "ℹ️",
            "SUCCESS": "✅",
            "ERROR": "❌",
            "START": "🚀",
            "DONE": "🎉",
        }

        icon = icons.get(level, "ℹ️")

        formatted = f"[{timestamp}] {icon} {message}"
        self.callback(formatted)
