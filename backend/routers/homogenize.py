"""
Router para el endpoint /homogenize.
Procesa datos crudos y devuelve la homogenización cincominutal.
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from typing import List

from models import (
    HomogenizedDataPoint,
    HistoryItem,
    RawDataPoint
)
from services.homogenization import homogenize

router = APIRouter()

# Almacenamiento volátil en memoria (lista de HistoryItem)
history_storage: List[HistoryItem] = []


def add_to_history(input_data: List, output_data: List[HomogenizedDataPoint]) -> None:
    """
    Agrega un nuevo cálculo al historial en memoria.
    """
    item = HistoryItem(
        timestamp=datetime.utcnow().isoformat() + "Z",
        input_count=len(input_data),
        output_count=len(output_data),
        data=output_data
    )
    history_storage.append(item)
    # Opcional: limitar el tamaño del historial (ej. últimos 50)
    if len(history_storage) > 50:
        history_storage.pop(0)

@router.post("/homogenize", response_model=List[HomogenizedDataPoint])
async def homogenize_endpoint(raw_data: List[RawDataPoint]):
    """
    Recibe una lista de datos crudos de la estación y devuelve los datos
    homogenizados a intervalos exactos de 5 minutos (cincominutales).
    """
    try:
        # Convertir los objetos Pydantic a diccionarios para el servicio
        raw_data_dicts = [item.dict() for item in raw_data]
        
        # Ejecutar algoritmo de homogenización
        homogenized = homogenize(raw_data_dicts)
        
        # Convertir resultado a objetos HomogenizedDataPoint
        result_points = [HomogenizedDataPoint(**row) for row in homogenized]
        
        # Guardar en historial
        add_to_history(raw_data, result_points)
        
        #return HomogenizeResponse(result=result_points)
        return result_points

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en homogenización: {str(e)}")

""" @router.post("/homogenize", response_model=HomogenizeResponse)
async def homogenize_endpoint(request: HomogenizeRequest):

    Recibe una lista de datos crudos de la estación y devuelve los datos
    homogenizados a intervalos exactos de 5 minutos (cincominutales).

    try:
        # Convertir los objetos Pydantic a diccionarios para el servicio
        raw_data_dicts = [item.dict() for item in request.data]
        
        # Ejecutar algoritmo de homogenización
        homogenized = homogenize(raw_data_dicts)
        
        # Convertir resultado a objetos HomogenizedDataPoint
        result_points = [HomogenizedDataPoint(**row) for row in homogenized]
        
        # Guardar en historial
        add_to_history(request.data, result_points)
        
        #return HomogenizeResponse(result=result_points)
        return result_points
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en homogenización: {str(e)}") """