from datetime import datetime 
import json
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from models import Log
from schemas import LogInput

# Funcion 1 save_log - guarda un log en la base de datos
# Convierte logs Pydantic en objetos ORM y los guarda en la BD eficientemente
def save_logs(db: Session, logs: List[LogInput]) -> int:

    # Momento en que el servidor recibe / procesa estos logs
    ahora = datetime.utcnow().isoformat()     # Convertir a string ISO obtenemos tiempo del sistema
    objetos_log = []                          # Lista de objetos Log para agregar a la BD

    for log in logs:
        #Convertimos el timestamp a string ISO (sqlite no tiene tipo datetime nativo)
        timestamp_str = log.timestamp.isoformat()
        # Convertimos el campo extra a string JSON si existe
        if log.extra is not None:
            extra_str = json.dumps(log.extra)
        else:
            extra_str = None

        nuevo_log = Log(
            timestamp=timestamp_str,
            received_at=ahora,
            service=log.service,
            severity=log.severity,
            message=log.message,
            extra=extra_str
        )
        objetos_log.append(nuevo_log)

    #Agregamos todos los logs a la sesion
    db.add_all(objetos_log)
    db.commit()

    #devolvemos la cantidad de logs guardados
    return len(objetos_log)

# get_logs_filtered construye dinámicamente una consulta SQL usando SQLAlchemy.
# Acepta filtros por servicio, severidad y fechas.
def get_logs_filtered(
    db: Session,
    service: Optional[str],
    severity: Optional[str],
    timestamp_range: Tuple[Optional[datetime], Optional[datetime]],
    received_range: Tuple[Optional[datetime], Optional[datetime]],
    limit: int,
    offset: int,
):
    query = db.query(Log)

    # --- Filtro por servicio ---
    if service is not None:
        query = query.filter(Log.service == service)

    # --- Filtro por severidad ---
    if severity is not None:
        query = query.filter(Log.severity == severity)

    # --- Filtros por timestamp (fecha del evento) ---
    timestamp_start, timestamp_end = timestamp_range

    if timestamp_start is not None:
        ts_start_str = timestamp_start.isoformat()
        query = query.filter(Log.timestamp >= ts_start_str)

    if timestamp_end is not None:
        ts_end_str = timestamp_end.isoformat()
        query = query.filter(Log.timestamp <= ts_end_str)

    # --- Filtros por received_at (fecha de recepción en el servidor) ---
    received_start, received_end = received_range

    if received_start is not None:
        rc_start_str = received_start.isoformat()
        query = query.filter(Log.received_at >= rc_start_str)

    if received_end is not None:
        rc_end_str = received_end.isoformat()
        query = query.filter(Log.received_at <= rc_end_str)

    # Ordenamos por received_at (podrías usar timestamp si preferís)
    query = query.order_by(Log.received_at)

    # Paginación
    query = query.offset(offset).limit(limit)

    # Ejecutamos la consulta y devolvemos la lista de objetos Log
    resultados = query.all()
    return resultados

