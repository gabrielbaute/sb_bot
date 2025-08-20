from typing import Optional, Dict
from app.core import ABSApiService

abs_api_service = ABSApiService()

def search_user(identificador: str) -> Optional[Dict[str, any]]:
    """Determina el método de búsqueda: por emaial, nombre de usuario o ID"""
    if "@" in identificador:
        return abs_api_service.get_user_by_email(identificador)
    elif len(identificador) > 30:  # Heurística para UUID
        return abs_api_service.get_user_by_id(identificador)
    else:
        return abs_api_service.get_user_by_username(identificador)
