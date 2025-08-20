from telegram.ext import CommandHandler, Application
from app.bot.commands import (
    start, 
    status_server, 
    get_all_users, 
    get_users_online, 
    deactivate_user, 
    activate_user, 
    get_inactive_users, 
    get_active_users,
    get_user_info,
    set_user_premium,
    help
)


def register_commands(application: Application) -> None:
    """Registra los comandos del bot."""
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("status", status_server))
    application.add_handler(CommandHandler("get_all_users", get_all_users))
    application.add_handler(CommandHandler("get_users_online", get_users_online))
    application.add_handler(CommandHandler("deactivate_user", deactivate_user))
    application.add_handler(CommandHandler("activate_user", activate_user))
    application.add_handler(CommandHandler("get_inactive_users", get_inactive_users))
    application.add_handler(CommandHandler("get_active_users", get_active_users))
    application.add_handler(CommandHandler("get_user_info", get_user_info))
    application.add_handler(CommandHandler("set_user_premium", set_user_premium))
    application.add_handler(CommandHandler("help", help))