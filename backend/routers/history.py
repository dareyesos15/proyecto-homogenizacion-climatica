"""
Router para el endpoint /history.
Devuelve los últimos cálculos de homogenización almacenados en memoria.
"""

from fastapi import APIRouter
from typing import List

from models import HistoryResponse
# Importamos la variable global desde el módulo de homogenize
from routers.homogenize import history_storage

router = APIRouter()


@router.get("/history", response_model=HistoryResponse)
async def get_history(limit: int = 10):
    """
    Recupera los últimos cálculos realizados.
    
    Parámetros opcionales:
    - limit: número máximo de registros a devolver (por defecto 10).
    
    Retorna una lista de objetos HistoryItem.
    """
    # Devolver los últimos 'limit' elementos del historial
    recent_history = history_storage[-limit:] if history_storage else []
    return HistoryResponse(history=recent_history)