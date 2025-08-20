from telegram import Update
from telegram.ext import ContextTypes

from app.bot_logger import get_logger
from app.core import ABSApiService

abs_api_service = ABSApiService()
logger = get_logger(f"[ABSBot: Command Module]")

async def get_inactive_users(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = abs_api_service.get_inactive_users()
    try:
        if users:
            user_lines = "\n".join([f"- <code>{user.get('username')}</code>" for user in users])
            message = f"<b>Usuarios inactivos:</b>\n{user_lines}"
            await update.message.reply_text(message, parse_mode='HTML')
    except Exception as e:
        logger.error(f"Error al obtener usuarios inactivos: {e}")