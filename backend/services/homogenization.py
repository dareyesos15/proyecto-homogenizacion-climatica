"""
Servicio de homogenización cincominutal.
Implementa las reglas definidas en la prueba técnica SIMAC.
"""

from datetime import datetime, timedelta
from typing import List, Dict, Optional, Any

# Columnas que deben ser tratadas como numéricas (para interpolación lineal)
NUMERIC_COLUMNS = {
    'temp', 'vel_viento', 'presion', 'humedad', 
    'ppt_cincom', 'rad_solar', 'evt_cincom'
}

# Columnas categóricas (se asignan por cercanía, sin interpolar)
CATEGORICAL_COLUMNS = {'dir_viento', 'dir_rosa'}

# Valor para datos no disponibles
ND = "ND"


def _parse_datetime(date_str: str, time_str: str) -> datetime:
    """
    Convierte fecha (DD/MM/YYYY) y hora (HH:MM:SS) en objeto datetime.
    Ejemplo: "11/5/2015", "19:36:21" -> datetime(2015, 5, 11, 19, 36, 21)
    """
    day, month, year = map(int, date_str.split('/'))
    hour, minute, second = map(int, time_str.split(':'))
    return datetime(year, month, day, hour, minute, second)


def _interpolate(t_target: datetime, t1: datetime, t2: datetime, v1: float, v2: float) -> float:
    """
    Interpolación lineal: f(t) = v1 + ((t - t1) / (t2 - t1)) * (v2 - v1)
    Retorna el valor interpolado en t_target.
    """
    if v1 is None or v2 is None:
        return None
    if t1 == t2:  # Evitar división por cero
        return v1
    fraction = (t_target - t1).total_seconds() / (t2 - t1).total_seconds()
    return v1 + fraction * (v2 - v1)


def _is_valid_numeric(value: any) -> bool:
    return value is not None and value != ND


def _to_float(value: any) -> Optional[float]:
    if not _is_valid_numeric(value):
        return None
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def _find_closest_data(
    target_time: datetime, 
    data_points: List[Dict], 
    window_minutes: int = 5
) -> tuple:
    """
    Busca en la lista de datos originales los puntos más cercanos antes y después
    del tiempo objetivo dentro de una ventana de ±window_minutes.
    
    Retorna:
        (punto_anterior, punto_posterior)
    donde cada punto es un dict con los datos originales o None si no existe.
    """
    window_start = target_time - timedelta(minutes=window_minutes)
    window_end = target_time + timedelta(minutes=window_minutes)
    
    prev_point = None
    next_point = None
    
    # La lista data_points debe estar ordenada por tiempo ascendente.
    for point in data_points:
        dt = _parse_datetime(point['Fecha'], point['Hora'])
        
        if window_start <= dt <= target_time:
            # Es un candidato para "anterior" (el más cercano al target)
            if prev_point is None or dt > _parse_datetime(prev_point['Fecha'], prev_point['Hora']):
                prev_point = point.copy()
                prev_point['_dt'] = dt  # guardamos datetime para cálculos posteriores
                
        elif target_time <= dt <= window_end:
            # Es un candidato para "posterior" (el más cercano al target)
            if next_point is None or dt < _parse_datetime(next_point['Fecha'], next_point['Hora']):
                next_point = point.copy()
                next_point['_dt'] = dt
                
    return prev_point, next_point


def homogenize(raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Transforma una lista de registros con tiempo irregular en registros
    a intervalos exactos de 5 minutos (cincominutales).
    
    Args:
        raw_data: Lista de diccionarios, cada uno con al menos 'Fecha' y 'Hora'.
                  El orden de los datos no importa, se ordenarán internamente.
    
    Returns:
        Lista de registros homogenizados con intervalos de 5 minutos.
    """
    if not raw_data:
        return []
    
    # 1. Ordenar datos por fecha/hora ascendente
    sorted_data = sorted(raw_data, key=lambda x: _parse_datetime(x['Fecha'], x['Hora']))
    
    # 2. Determinar el rango de tiempos objetivo (inicio y fin redondeados a 5 minutos)
    first_dt = _parse_datetime(sorted_data[0]['Fecha'], sorted_data[0]['Hora'])
    last_dt = _parse_datetime(sorted_data[-1]['Fecha'], sorted_data[-1]['Hora'])
    
    # Redondear hacia abajo al múltiplo de 5 minutos más cercano
    start_time = first_dt.replace(minute=(first_dt.minute // 5) * 5, second=0, microsecond=0)
    # Redondear hacia arriba al múltiplo de 5 minutos más cercano
    end_time = last_dt.replace(minute=((last_dt.minute // 5) + 1) * 5, second=0, microsecond=0)
    if last_dt.minute % 5 == 0 and last_dt.second == 0:
        end_time = last_dt  # si ya es exacto, no sumar 5 minutos extra
    
    # 3. Generar la serie de tiempos objetivo cada 5 minutos
    result = []
    current_target = start_time
    while current_target <= end_time:
        # Buscar los puntos anterior y posterior dentro de ±5 minutos
        prev, nxt = _find_closest_data(current_target, sorted_data, window_minutes=5)
        
        # Crear registro base con fecha y hora objetivo
        new_row = {
            'Fecha': current_target.strftime('%d/%m/%Y'),
            'Hora': current_target.strftime('%H:%M:%S')
        }
        
        # Procesar cada columna de datos (excepto Fecha y Hora)
        # Tomamos una muestra de las claves de los datos originales
        sample_keys = set()
        for row in sorted_data:
            sample_keys.update(row.keys())
        columns = [k for k in sample_keys if k not in ('Fecha', 'Hora')]
        
        for col in columns:
            # Obtener valores de los puntos encontrados
            val_prev = prev.get(col) if prev else None
            val_next = nxt.get(col) if nxt else None
            
            # Calcular diferencias de tiempo en minutos (absolutas)
            diff_prev = None
            diff_next = None
            if prev:
                diff_prev = abs((current_target - prev['_dt']).total_seconds()) / 60.0
            if nxt:
                diff_next = abs((nxt['_dt'] - current_target).total_seconds()) / 60.0
            
            # Aplicar reglas según el tipo de columna
            if col in NUMERIC_COLUMNS:
                # Reglas para variables numéricas
                prev_value = _to_float(val_prev)
                next_value = _to_float(val_next)

                if (diff_prev is not None and diff_prev <= 5.0 and 
                    diff_next is not None and diff_next <= 5.0):
                    # Ambos dentro de 5 minutos: interpolar linealmente
                    if prev_value is not None and next_value is not None:
                        new_row[col] = round(_interpolate(
                            current_target, prev['_dt'], nxt['_dt'], 
                            prev_value, next_value
                        ), 2)
                    else:
                        new_row[col] = ND
                elif (diff_prev is not None and diff_prev < 2.5 and 
                      (diff_next is None or diff_next > 5.0)):
                    # Solo anterior válido y a menos de 2.5 min
                    new_row[col] = val_prev if prev_value is not None else ND
                elif (diff_next is not None and diff_next < 2.5 and 
                      (diff_prev is None or diff_prev > 5.0)):
                    # Solo posterior válido y a menos de 2.5 min
                    new_row[col] = val_next if next_value is not None else ND
                else:
                    new_row[col] = ND
            else:
                # Para variables categóricas (dir_viento, dir_rosa)
                # Se toma el valor del punto más cercano que esté dentro de los 5 minutos.
                # Si ambos están dentro de 5 min, se elige el de menor diferencia temporal.
                candidates = []
                if prev and diff_prev and diff_prev <= 5.0 and val_prev not in (None, ND):
                    candidates.append((diff_prev, val_prev))
                if nxt and diff_next and diff_next <= 5.0 and val_next not in (None, ND):
                    candidates.append((diff_next, val_next))
                
                if candidates:
                    # Elegir el más cercano
                    candidates.sort(key=lambda x: x[0])
                    new_row[col] = candidates[0][1]
                else:
                    new_row[col] = ND
        
        result.append(new_row)
        current_target += timedelta(minutes=5)
    
    return result