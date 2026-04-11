from typing import List, Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from db.models import HomogenizationRun, HomogenizedPoint


def _convert_to_string(value: Any) -> str:
    """
    Convierte cualquier valor a string.
    Si es None, retorna 'ND'.
    Si es un número, retorna su representación en string.
    """
    if value is None:
        return "ND"
    if isinstance(value, str):
        return value
    return str(value)


async def save_homogenized_run(
    session: AsyncSession,
    input_count: int,
    output_count: int,
    homogenized_points: List[dict]
) -> int:
    # Convertir todos los valores a strings para compatibilidad con la BD
    converted_points = []
    for point in homogenized_points:
        converted_point = {
            key: _convert_to_string(value) if key not in ("Fecha", "Hora") else value
            for key, value in point.items()
        }
        converted_points.append(converted_point)
    
    run = HomogenizationRun(
        input_count=input_count,
        output_count=output_count,
        points=[HomogenizedPoint(**point) for point in converted_points],
    )
    session.add(run)
    await session.commit()
    await session.refresh(run)
    return run.id


async def fetch_history_runs(session: AsyncSession, limit: int = 10) -> List[dict]:
    result = await session.execute(
        select(HomogenizationRun)
        .options(selectinload(HomogenizationRun.points))
        .order_by(HomogenizationRun.created_at.desc())
        .limit(limit)
    )
    runs = result.scalars().all()

    history = []
    for run in runs:
        history.append(
            {
                "timestamp": run.created_at.isoformat() if run.created_at else None,
                "input_count": run.input_count,
                "output_count": run.output_count,
                "data": [
                    {
                        "Fecha": point.Fecha,
                        "Hora": point.Hora,
                        "temp": point.temp,
                        "vel_viento": point.vel_viento,
                        "dir_viento": point.dir_viento,
                        "dir_rosa": point.dir_rosa,
                        "presion": point.presion,
                        "humedad": point.humedad,
                        "ppt_cincom": point.ppt_cincom,
                        "rad_solar": point.rad_solar,
                        "evt_cincom": point.evt_cincom,
                    }
                    for point in run.points
                ],
            }
        )
    return history
