from dataclasses import dataclass
from app.config import Config


class ScoketConfig:
    USE_HTTPS = "https"
    USE_HTTP = "http"
    HOSTNAME = Config.HOSTNAME
    PORT = Config.PORT
    USERNAME = Config.ABS_USERNAME
    PASSWORD = Config.ABS_PASSWORD
    SOCKET_EVENTS = ["user_added", "user_removed", "user_online", "user_stream_update"]

    @classmethod
    def https_base_url(cls):
        return f"{cls.USE_HTTPS}://{cls.HOSTNAME}"

    @classmethod
    def http_base_url(cls):
        return f"{cls.USE_HTTP}://{cls.HOSTNAME}:{cls.PORT}"