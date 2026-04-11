from typing import List, Union

from sqlalchemy.ext.asyncio import AsyncSession

from models import HistoryItem, HomogenizedDataPoint
from repositories.homogenization import fetch_history_runs


def _convert_field(value: str, field_name: str) -> Union[float, str, None]:
    """
    Convierte valores de string de vuelta a tipos apropiados.
    Campos numéricos se convierten a float, "ND" se mantiene como string.
    """
    numeric_fields = {
        "temp", "vel_viento", "presion", "humedad",
        "ppt_cincom", "rad_solar", "evt_cincom"
    }
    
    if value == "ND" or value is None:
        return "ND" if value == "ND" else None
    
    if field_name in numeric_fields:
        try:
            return float(value)
        except (ValueError, TypeError):
            return "ND"
    
    return value


async def get_history_items(session: AsyncSession, limit: int = 10) -> List[HistoryItem]:
    history_rows = await fetch_history_runs(session, limit)

    history_items = []
    for row in history_rows:
        converted_data = []
        for item in row["data"]:
            converted_item = {
                "Fecha": item["Fecha"],
                "Hora": item["Hora"],
                "temp": _convert_field(item["temp"], "temp"),
                "vel_viento": _convert_field(item["vel_viento"], "vel_viento"),
                "dir_viento": item["dir_viento"],
                "dir_rosa": item["dir_rosa"],
                "presion": _convert_field(item["presion"], "presion"),
                "humedad": _convert_field(item["humedad"], "humedad"),
                "ppt_cincom": _convert_field(item["ppt_cincom"], "ppt_cincom"),
                "rad_solar": _convert_field(item["rad_solar"], "rad_solar"),
                "evt_cincom": _convert_field(item["evt_cincom"], "evt_cincom"),
            }
            converted_data.append(HomogenizedDataPoint(**converted_item))
        
        history_items.append(
            HistoryItem(
                timestamp=row["timestamp"],
                input_count=row["input_count"],
                output_count=row["output_count"],
                data=converted_data,
            )
        )
    return history_items
