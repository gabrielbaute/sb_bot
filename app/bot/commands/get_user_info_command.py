from telegram import Update
from telegram.ext import ContextTypes
from datetime import datetime

from app.bot_logger import get_logger
from app.bot.utils import search_user

logger = get_logger(f"[ABSBot: Command Module]")

async def get_user_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        identificador = " ".join(context.args)
        user = search_user(identificador)

        if user:
            fecha_creacion = datetime.fromtimestamp(user.get("createdAt", 0) / 1000).strftime("%Y-%m-%d %H:%M:%S")
            message = f"""
            <b>Información del usuario:</b>
            - <b>Nombre de usuario:</b> <code>{user.get("username", "Desconocido")}</code>
            - <b>ID:</b> <code>{user.get("id", "Desconocido")}</code>
            - <b>Tipo de usuario:</b> <code>{user.get("type", "Desconocido")}</code>
            - <b>Fecha de creación:</b> <code>{fecha_creacion}</code>
            - <b>Email:</b> <code>{user.get("email", "No Registrado")}</code>
            - <b>Activo:</b> <code>{user.get("isActive", "Desconocido")}</code>
            """
            logger.info(f"Información del usuario: {user.get('id')}")
            await update.message.reply_text(message, parse_mode='HTML')
            return
    except Exception as e:
        logger.error(f"Error al obtener información del usuario: {e}")
    await update.message.reply_text("Error al obtener información del usuario")