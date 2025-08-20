from telegram import Update
from telegram.ext import ContextTypes

from app.bot_logger import get_logger
from app.core import ABSApiService

abs_api_service = ABSApiService()
logger = get_logger(f"[ABSBot: Command Module]")

async def help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    server_status = abs_api_service.server_status()
    message = """
    <b>Comandos disponibles:</b>
    - /start : Inicializa el bot
    - /status : Estado del servidor
    - /get_all_users : Lista de todos los usuarios
    - /get_users_online : Usuarios conectados
    - /deactivate_user : Desactiva un usuario
    - /activate_user : Activa un usuario
    - /get_inactive_users : Usuarios inactivos
    - /get_active_users : Usuarios activos
    - /get_user_info : Información de usuario
    - /set_user_premium : Asigna permisos premium
    """
    await update.message.reply_text(message, parse_mode='HTML')

    logger.info("Mensaje de inicialización enviado")