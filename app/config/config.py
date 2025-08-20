import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Clase de configuración del proyecto."""

    """Audiobookshelf API configuration."""
    HOSTNAME = os.getenv('HOSTNAME', 'localhost')
    PORT: int = int(os.getenv('PORT', 13378))
    SERVER_URL: str = os.getenv('SERVER_URL', 'http://localhost:13378')
    ABS_USERNAME: str = os.getenv('ABS_USERNAME', 'root')
    ABS_PASSWORD: str = os.getenv('ABS_PASSWORD')
    API_KEY: str = os.getenv('API_KEY')
    
    VERSION: str = '0.1.0'
    """Logging configuration."""
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    """Telegram Bot configuration."""
    TELEGRAM_BOT_TOKEN: str = os.getenv('TELEGRAM_BOT_TOKEN')
    TELEGRAM_CHAT_ID: str = os.getenv('TELEGRAM_CHAT_ID')

    """Scheduler configuration."""
    SCHEDULER_TIME_HOUR = os.getenv('SCHEDULER_TIME_HOUR', '8')
    SCHEDULER_TIME_MINUTE = os.getenv('SCHEDULER_TIME_MINUTE', '15')
    TZ = os.getenv('TZ', 'America/Caracas')

    @classmethod
    def get_server_url(cls) -> str:
        """Get the server URL."""
        return cls.SERVER_URL
    
    @classmethod
    def get_username(cls) -> str:
        """Get the audiobookshelf username."""
        return cls.ABS_USERNAME
    
    @classmethod
    def get_password(cls) -> str:
        """Get the audiobookshelf password."""
        return cls.ABS_PASSWORD

    @classmethod
    def get_abs_api_key(cls) -> str:
        """Get the audiobookshelf api key."""
        return cls.API_KEY