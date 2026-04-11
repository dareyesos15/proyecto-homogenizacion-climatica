"""
Router para el endpoint /homogenize.
Procesa datos crudos y guarda los resultados homogenizados en PostgreSQL.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from db.database import get_session
from models import HomogenizedDataPoint, RawDataPoint
from repositories.homogenization import save_homogenized_run
from services.homogenization import homogenize

router = APIRouter()


@router.post("/homogenize", response_model=List[HomogenizedDataPoint])
async def homogenize_endpoint(
    raw_data: List[RawDataPoint],
    session: AsyncSession = Depends(get_session)
):
    """
    Recibe una lista de datos crudos de la estación y devuelve los datos
    homogenizados a intervalos exactos de 5 minutos (cincominutales).
    """
    try:
        raw_data_dicts = [item.dict() for item in raw_data]
        homogenized = homogenize(raw_data_dicts)
        result_points = [HomogenizedDataPoint(**row) for row in homogenized]

        await save_homogenized_run(
            session=session,
            input_count=len(raw_data_dicts),
            output_count=len(result_points),
            homogenized_points=[point.dict() for point in result_points],
        )

        return result_points

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en homogenización: {str(e)}")
