import socketio
import asyncio
from threading import Thread
from app.core.socket_client import ScoketConfig, login
from app.bot_logger import get_logger

logger = get_logger("[ABSSocketService]")

class SocketListener:
    def __init__(self, notify_callback, loop):
        self.notify_callback = notify_callback
        self.loop = loop
        self.sio = socketio.Client(reconnection=True, reconnection_attempts=5, reconnection_delay=2)
        self.api_token = None
        self.thread = None

    def safe_notify(self, text):
        if text:
            asyncio.run_coroutine_threadsafe(self.notify_callback(text), self.loop)

    def _register_events(self):
        """Eventos del socket."""

        # Conexión
        @self.sio.event
        def connect():
            logger.info("✅ Conectado al socket")
            self.sio.emit("auth", self.api_token)

        @self.sio.event
        def disconnect():
            logger.warning("⚠️ Desconectado del socket")

        @self.sio.event
        def connect_error(data):
            logger.warning(f"❌ Error de conexión al socket: {data}")
            self.safe_notify("❌ Error de conexión al socket")

        @self.sio.event
        def reconnect_failed():
            logger.error("🔌 Reintento de conexión fallido")
            self.safe_notify("🔌 Reintento de conexión fallido")
        
        # Eventos de autenticación
        @self.sio.on("init")
        def on_init(data):
            logger.info("🔐 Autenticación exitosa")
            self.safe_notify("🔐 Socket autenticado correctamente")

        # Eventos de usuario
        @self.sio.on("user_added")
        def on_user_added(data):
            logger.debug(f"👤 Nuevo usuario creado: {data}")
            msg = f"👤 Nuevo usuario creado:\n\n📛 {data.get('username')}\n🆔 {data.get('id')}\n Email: {data.get('email')}\n Tipo: {data.get('type')}"
            self.safe_notify(msg)

        @self.sio.on("user_removed")
        def on_user_removed(data):
            logger.debug(f"🗑️ Usuario eliminado: {data}")
            msg = f"🗑️ Usuario eliminado:\n\n📛 {data.get('username')}\n🆔 {data.get('id')}\n Email: {data.get('email')}\n Tipo: {data.get('type')}"
            self.safe_notify(msg)
        
        @self.sio.on("user_online")
        def on_user_online(data):
            logger.debug(f"🟢 Usuario en línea: {data}")
            msg = f"🟢 Usuario en línea: {data.get('username')}"
            self.safe_notify(msg)
        
        @self.sio.on("user_offline")
        def on_user_offline(data):
            logger.debug(f"🔴 Usuario fuera de línea: {data}")
            msg = f"🔴 Usuario fuera de línea: {data.get('username')}"
            self.safe_notify(msg)
        
        @self.sio.on("user_updated")
        def on_user_updated(data):
            logger.debug(f"🔄 Usuario actualizado: {data}")
            msg = f"🔄 El usario {data.get('username')} ha sido actualizado."
            self.safe_notify(msg)

        # Eventos de backup
        @self.sio.on("backup_applied")
        def on_backup_applied(data):
            logger.debug(f"💾 Backup aplicado: {data}")
            msg = f"💾 Backup aplicado: {data}"
            self.safe_notify(msg)

    def _run(self):
        self.api_token = login()
        if not self.api_token:
            logger.error("❌ No se pudo obtener el token")
            return

        self._register_events()

        try:
            logger.info("🔌 Conectando al socket...")
            self.sio.connect(ScoketConfig.https_base_url())
            self.sio.wait()
        except Exception as e:
            self.safe_notify(f"❌ Error de conexión al socket: {e}")

    def start(self):
        self.thread = Thread(target=self._run, daemon=True)
        self.thread.start()

    def stop(self):
        if self.sio.connected:
            self.sio.disconnect()
        if self.loop.is_running():
            self.loop.call_soon_threadsafe(self.loop.stop)
        logger.info("🛑 SocketListener detenido")

    def restart(self):
        self.stop()
        self.start()
