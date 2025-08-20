import os
import requests
from app.core.socket_client.config import ScoketConfig
from app.config import Config
from app.bot_logger import get_logger

logger = get_logger("[ABSSocketService]")

def login():
    """Se loguea al socket server"""

    logger.info(f"🔐 Iniciando login... ")
    url = f"{ScoketConfig.https_base_url()}/login"
    payload = {"username": ScoketConfig.USERNAME, "password": ScoketConfig.PASSWORD}
    logger.debug(f"Pyload: {payload}")

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        logger.info("✅ Login exitoso")
        return response.json().get("user", {}).get("token")
    except Exception as e:
        logger.error(f"❌ Error en login: {e}")
        return None
