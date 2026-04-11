"""
Modelos de datos para la API de homogenización.
Utiliza Pydantic para validación y serialización.
"""

from pydantic import BaseModel
from typing import Optional, List, Union, Literal

NumericOrND = Union[float, Literal['ND']]


class RawDataPoint(BaseModel):
    """
    Representa un registro de datos crudos (sin procesar) de la estación.
    Campos según Tabla 1 del documento de prueba técnica.
    """
    Fecha: str                         # Formato "DD/MM/YYYY"
    Hora: str                          # Formato "HH:MM:SS"
    temp: Optional[NumericOrND] = None
    vel_viento: Optional[NumericOrND] = None
    dir_viento: Optional[str] = None
    dir_rosa: Optional[str] = None
    presion: Optional[NumericOrND] = None
    humedad: Optional[NumericOrND] = None
    ppt_cincom: Optional[NumericOrND] = None
    rad_solar: Optional[NumericOrND] = None
    evt_cincom: Optional[NumericOrND] = None


class HomogenizedDataPoint(BaseModel):
    """
    Representa un registro homogenizado a intervalo cincominutal.
    Los campos son idénticos a RawDataPoint, pero todos pueden ser "ND".
    """
    Fecha: str
    Hora: str
    temp: Optional[NumericOrND] = None
    vel_viento: Optional[NumericOrND] = None
    dir_viento: Optional[str] = None
    dir_rosa: Optional[str] = None
    presion: Optional[NumericOrND] = None
    humedad: Optional[NumericOrND] = None
    ppt_cincom: Optional[NumericOrND] = None
    rad_solar: Optional[NumericOrND] = None
    evt_cincom: Optional[NumericOrND] = None

    class Config:
        # Permitir que los campos sean "ND" (string) aunque el tipo sea float/str
        # Se manejará en la lógica de negocio, aquí solo se valida la estructura.
        pass


class HomogenizeRequest(BaseModel):
    """
    Petición esperada en el endpoint /homogenize.
    Contiene una lista de puntos de datos crudos.
    """
    data: List[RawDataPoint]


class HomogenizeResponse(BaseModel):
    """
    Respuesta del endpoint /homogenize.
    Contiene la lista de datos homogenizados.
    """
    result: List[HomogenizedDataPoint]


class HistoryItem(BaseModel):
    """
    Elemento del historial de cálculos (volátil).
    Incluye timestamp y los datos resultantes.
    """
    timestamp: str          # ISO format datetime
    input_count: int        # Número de registros de entrada
    output_count: int       # Número de registros de salida
    data: List[HomogenizedDataPoint]   # Resultado homogenizado


class HistoryResponse(BaseModel):
    """
    Respuesta del endpoint /history.
    Contiene una lista de items del historial.
    """
    history: List[HistoryItem]