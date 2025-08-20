import asyncio
from telegram.ext import Application

from app.config import Config
from app.bot_logger import get_logger
from app.bot.command_register import register_commands
from app.bot.utils import AdminNotifier, get_banner
from app.core import SocketListener

logger = get_logger("[ABSBot]")
TOKEN = Config().TELEGRAM_BOT_TOKEN

async def post_init(application: Application):
    """Función que se ejecuta después de que la aplicación se haya inicializado."""

    logger.info("🔗 Cerrando webhook del bot de Telegram...")
    await application.bot.delete_webhook(drop_pending_updates=True)

def main():
    logger.info(get_banner("ABSBot"))    
    logger.info("🔗 Iniciando el bot de Telegram...")

    # Verifica que el token esté 
    if not TOKEN:
        logger.error("❌ No se encontró TELEGRAM_BOT_KEY en las variables de entorno")
        raise ValueError("Token de Telegram no configurado")
    else:
        logger.info("✅ Token de Telegram encontrado")

    application = Application.builder().token(TOKEN).post_init(post_init).build()
    
    # Handlers
    register_commands(application)

    # Inicia el listener de socket en segundo plano y esperar mensajes
    notifier = AdminNotifier(token=Config.TELEGRAM_BOT_TOKEN, chat_id=Config.TELEGRAM_CHAT_ID)
    loop = asyncio.get_event_loop()
    socket_listener = SocketListener(notifier.send, loop)
    socket_listener.start()

    try:
        logger.info("Bot iniciado. Usa /start para ver las opciones")
        application.run_polling()
    except Exception as e:
        logger.error(f"Error al iniciar el bot: {e}")
        raise e