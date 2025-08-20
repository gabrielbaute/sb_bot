from telegram import Update
from telegram.ext import ContextTypes

from app.bot_logger import get_logger
from app.core import ABSApiService
from app.bot.utils import search_user

abs_api_service = ABSApiService()
logger = get_logger(f"[ABSBot: Command Module]")

async def deactivate_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        identificador = " ".join(context.args)
        user = search_user(identificador)
        if user:
            abs_api_service.set_user_active_state(user.get("id"), False)
            logger.info(f"Usuario {user.get('username')} desactivado")
            message = f"<b>Usuario activado:</b> <code>{user.get('username')}</code> desactivado"
            await update.message.reply_text(message, parse_mode='HTML')
            return
    except Exception as e:
        logger.error(f"Error al desactivar usuario: {e}")
    await update.message.reply_text("Error al desactivar usuario")