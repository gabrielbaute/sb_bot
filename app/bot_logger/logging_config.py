import io
import sys
import logging
from pathlib import Path
from datetime import datetime

from app.config import Config, LocalTimeFormatter
class LoggerConfig:
    """Configura logging para ver errores."""
    def __init__(self):
        """Inicializa la configuración del logger."""
        self.file = self.log_file
        
        # Asegura que el directorio de logs exista
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    log_file = logs_dir / f"bot_{datetime.now().strftime('%Y-%m-%d')}.log"

    def setup_logging(self):
        """Configura el logger con formato y zona horaria local."""
        tz = Config.TZ
        formatter = LocalTimeFormatter(
            fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S',
            tz=tz
        )

        file_handler = logging.FileHandler(self.log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)

        stream_handler = logging.StreamHandler(stream=sys.stdout)
        stream_handler.setFormatter(formatter)

        logging.basicConfig(
            level=logging.INFO,
            handlers=[file_handler, stream_handler]
        )

        logging.getLogger("httpx").setLevel(logging.WARNING)
        logging.getLogger("telegram.ext").setLevel(logging.WARNING)

        if sys.platform == "win32":
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

        return logging.getLogger(__name__)

    """
    def setup_logging(self):
        Configura el logger con formato y nivel de logging.
        logging.basicConfig(
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            level=logging.INFO,
            handlers=[
                logging.FileHandler(self.log_file, encoding='utf-8'),
                logging.StreamHandler(stream=sys.stdout),
            ]
        )

        # Silenciar módulos ruidosos
        logging.getLogger("httpx").setLevel(logging.WARNING)
        logging.getLogger("telegram.ext").setLevel(logging.WARNING)

        # Configuración adicional para la consola en Windows
        if sys.platform == "win32":
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        
        logger = logging.getLogger(__name__)
        
        return logger
    """