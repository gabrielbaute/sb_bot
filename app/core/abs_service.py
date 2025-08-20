import requests
from typing import List, Dict, Optional

from app.bot_logger import get_logger
from app.config import Config

logger = get_logger("[ABSApiService]")

class ABSApiService:
    def __init__(self):
        self.server_url = Config.SERVER_URL
        self.api_key = Config.API_KEY
        self.headers = {"Authorization": f"Bearer {self.api_key}"}

    # Server Status Methods
    def healthcheck(self) -> bool:
        """Checa el estado del servidor."""
        url = f"{self.server_url}/healthcheck"
        try:
            response = requests.get(url)
            return response.status_code == 200
        except requests.RequestException as e:
            logger.error(f"Error al hacer healthcheck: {e}")
            return False
    
    def server_status(self) -> Dict[str, any]:
        """Checa el estado del servidor."""
        url = f"{self.server_url}/status"
        try:
            response = requests.get(url)
            return response.json()
        except requests.RequestException as e:
            logger.error(f"Error al hacer healthcheck: {e}")
            return {}
    
    def ping_server(self) -> bool:
        """Checa el estado del servidor."""
        url = f"{self.server_url}/ping"
        try:
            response = requests.get(url)
            json_response = response.json()
            if json_response.get("success") == "true":
                return True
            return False
        except requests.RequestException as e:
            logger.error(f"Error al hacer ping al servidor: {e}")
            return False
    
    # Getting Users Methods
    def get_all_users(self) -> Optional[List[Dict]]:
        """Obtiene TODOS los usuarios."""
        url = f"{self.server_url}/api/users"
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                return response.json().get("users", [])
            return None
        except requests.RequestException as e:
            logger.error(f"Error al obtener usuarios: {e}")
            return None
    
    def get_users_online(self) -> Optional[List[Dict]]:
        """Obtiene TODOS los usuarios online."""
        url = f"{self.server_url}/api/users/online"
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                return response.json().get("usersOnline", [])
            return None
        except requests.RequestException as e:
            logger.error(f"Error al obtener usuarios online: {e}")
            return None
    
    def get_user_by_id(self, user_id: str) -> Dict[str, any]:
        """Obtiene un usuario por su ID."""
        url = f"{self.server_url}/api/users/{user_id}"
        try:
            response = requests.get(url, headers=self.headers)
            return response.json()
        except requests.RequestException as e:
            logger.error(f"Error al obtener usuario: {e}")
            return {}
    
    def get_user_by_username(self, username: str) -> Optional[Dict[str, any]]:
        """Obtiene un usuario por su username."""
        users = self.get_all_users()
        try:
            if users:
                for user in users:
                    if user.get("username") == username:
                        return user
        except Exception as e:
            logger.error(f"Error al obtener usuario por username: {e}")
            return None
    
    def get_user_by_email(self, email: str) -> Optional[Dict[str, any]]:
        """Obtiene un usuario por su email."""
        users = self.get_all_users()
        try:
            if users:
                for user in users:
                    if user.get("email") == email:
                        return user
        except Exception as e:
            logger.error(f"Error al obtener usuario por email: {e}")
            return None
    
    def get_active_users(self) -> Optional[List[Dict[str, any]]]:
        """Obtiene TODOS los usuarios activos."""
        users = self.get_all_users()
        try:
            if users:
                return [user for user in users if user.get("isActive")]
        except Exception as e:
            logger.error(f"Error al obtener usuarios activos: {e}")
            return None
    
    def get_inactive_users(self) -> Optional[List[Dict[str, any]]]:
        """Obtiene TODOS los usuarios inactivos."""
        users = self.get_all_users()
        try:
            if users:
                return [user for user in users if not user.get("isActive")]
        except Exception as e:
            logger.error(f"Error al obtener usuarios inactivos: {e}")
            return None

    # Updating Users Methods
    def update_user(self, user_id: str, data: Dict[str, any]) -> Optional[Dict[str, any]]:
        """Actualiza atributos de un usuario por ID."""
        url = f"{self.server_url}/api/users/{user_id}"
        try:
            response = requests.patch(url, headers={**self.headers, "Content-Type": "application/json"}, json=data)
            if response.status_code == 200:
                return response.json()
            logger.error(f"Error al actualizar usuario {user_id}: {response.status_code} - {response.text}")
            return None
        except requests.RequestException as e:
            logger.error(f"Excepción al actualizar usuario {user_id}: {e}")
            return None

    def set_user_active_state(self, user_id: str, active: bool) -> Optional[Dict[str, any]]:
        """Activa o desactiva un usuario."""
        return self.update_user(user_id, {"isActive": active})

    def set_premium_permissions(self, user_id: str, enable: bool) -> Optional[Dict[str, any]]:
        """Asigna o revoca permisos premium a un usuario."""
        permissions = {
            "download": enable,
            "accessAllLibraries": enable,
            "accessAllTags": enable,
            "accessExplicitContent": enable
        }
        return self.update_user(user_id, {"permissions": permissions})