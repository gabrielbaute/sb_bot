from telegram import Update
from telegram.ext import ContextTypes

from app.bot_logger import get_logger
from app.core import ABSApiService
from app.bot.utils import search_user

abs_api_service = ABSApiService()
logger = get_logger(f"[ABSBot: Command Module]")

async def set_user_premium(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        identificador = " ".join(context.args)
        user = search_user(identificador)
        if user:
            abs_api_service.set_premium_permissions(user.get("id"), enable=True)
            logger.info(f"Permisos premium asignados a {user.get('username')}")
            await update.message.reply_text(f"Permisos premium asignados a {user.get('username')}")
            return
    except Exception as e:
        logger.error(f"Error al asignar permisos premium: {e}")
    await update.message.reply_text("Error al asignar permisos premium")