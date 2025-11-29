# Contrato oficial entre mi API y cualquier cliente
from datetime import datetime                       #fechas y horas
from typing import Optional, Dict, Any, List        #tipos de datos
from pydantic import BaseModel, Field               #pydantic es la libreria de validacion de datos

# Entrada para POST / logs
class LogInput(BaseModel):
    timestamp: datetime = Field(
        ...,
        description="Fecha y hora del evento en formato ISO 8601"
    )
    service: str = Field(
        ...,
        description="Nombre del servicio que genera el log"
    )
    severity: str = Field(
        ...,
        description="Nivel de severidad: INFO, DEBUG, WARNING, ERROR, CRITICAL"
    )
    message: str = Field(
        ...,
        description="Descripcion detallada del evento"
    )
    extra: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Informacion adicional opcional (ej: user_id, ip, request_id)"
    )

    #Salida para GET / logs

class LogOutput(BaseModel):
    id: int
    timestamp: datetime
    received_at: datetime
    service: str 
    severity: str
    message: str
    extra: Optional[Dict[str,Any]]= None

# Modelo de respuesta para POST / logs
# Este modelo indica cuantos logs se guardaron y detalles de los invalidos
class PostLogsResult(BaseModel):
    saved: int
    invalid: int
    invalid_logs: Optional[List[Dict[str, Any]]] = None

