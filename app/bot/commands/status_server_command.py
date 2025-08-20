from telegram import Update
from telegram.ext import ContextTypes

from app.bot_logger import get_logger
from app.core import ABSApiService

abs_api_service = ABSApiService()
logger = get_logger(f"[ABSBot: Command Module]")

async def status_server(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        server_status = abs_api_service.server_status()
        message = f"""
<b>Información del servidor:</b>
- <b>Version:</b> <code>{server_status.get("serverVersion", "Desconocida")}</code>
- <b>Inicializado:</b> <code>{server_status.get("isInit", "Desconocido")}</code>
- <b>Idioma de, servidor:</b> <code>{server_status.get("language", "Desconocido")}</code>
- <b>Métodos de autenticación:</b> <code>{server_status.get("authMethods", "Desconocidos")}</code>
    """
        await update.message.reply_text(message, parse_mode='HTML')
    except Exception as e:
        logger.error(f"Error al obtener el estado del servidor: {e}")