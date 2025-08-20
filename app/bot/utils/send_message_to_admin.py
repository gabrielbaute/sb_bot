from telegram import Bot
from typing import Optional

from app.bot_logger import get_logger

logger = get_logger("[ABSNotifier]")

class AdminNotifier:
    def __init__(self, token: str, chat_id: str):
        """Inicializa el notifier"""
        logger.info("Inicializando notifier")
        self.bot = Bot(token)
        self.chat_id = chat_id

    async def send(self, text: Optional[str] = None):
        """Envía un mensaje al administrador"""
        try:
            if not text:
                logger.warning("Intento de enviar mensaje vacío al administrador")
                return

            logger.info(f"Enviando mensaje al administrador: {text[:35]}")
            await self.bot.send_message(chat_id=self.chat_id, text=text)

        except Exception as e:
            logger.error(f"Error al enviar mensaje al administrador: {e}")
            raise e