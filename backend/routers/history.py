"""
Router para el endpoint /history.
Devuelve los últimos cálculos de homogenización almacenados en PostgreSQL.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.database import get_session
from models import HistoryResponse
from services.history import get_history_items

router = APIRouter()


@router.get("/history", response_model=HistoryResponse)
async def get_history(
    limit: int = 10,
    session: AsyncSession = Depends(get_session)
):
    """
    Recupera los últimos cálculos realizados desde la base de datos.

    Parámetros opcionales:
    - limit: número máximo de registros a devolver (por defecto 10).

    Retorna una lista de objetos HistoryItem.
    """
    history_items = await get_history_items(session=session, limit=limit)
    return HistoryResponse(history=history_items)
