# main.py
from typing import List, Optional
from datetime import datetime
import json

from fastapi import FastAPI, Depends, Header
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Log
from schemas import LogInput, LogOutput, PostLogsResult
from auth import validate_token
import crud

VALID_SEVERITIES = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

# Crear las tablas en la base de datos (si no existen)
Base.metadata.create_all(bind=engine)

# Instancia principal de FastAPI
app = FastAPI(
    title="Distributed Logging Service",
    version="1.0.0",
    description="Servicio centralizado para recibir y consultar logs de múltiples servicios.",
)
@app.post("/api/v1/logs", response_model=PostLogsResult, status_code=201)
def post_logs(
    payload: List[LogInput],
    authorization: Optional[str] = Header(None, alias="Authorization"),
    db: Session = Depends(get_db),
):
    """
    Recibe uno o varios logs en formato JSON.
    - Valida el token enviado en el header Authorization.
    - Verifica que el campo `service` coincida con el servicio del token.
    - Guarda los logs en la base de datos.
    - Devuelve cuántos se guardaron y cuantos rechazados.
    """
    # 1) Validar el token
    service_name = validate_token(authorization)

    # 2) El endpoint siempre recibe una lista de logs (incluso si es 1 item)
    logs = payload

    valid_logs: List[LogInput] = []
    invalid_logs_info: List[dict] = []

    # Validar cada log ocntra el servicio del token
    for index, log in enumerate(logs):
        if log.service != service_name:
            invalid_logs_info.append({
                "index": index,
                "service_in_body": log.service,
                "service_from_token": service_name,
                "error": f"El campo 'service' ({log.service}) no coincide con el servicio del token ({service_name})."
            })
            continue

        # Validar que la severidad sea una de las permitidas
        if log.severity not in VALID_SEVERITIES:
            invalid_logs_info.append({
                "index": index,
                "service_in_body": log.service,
                "severity_in_body": log.severity,
                "error": f"La severidad '{log.severity}' no es válida. Valores permitidos: {', '.join(VALID_SEVERITIES)}."
            })
            continue
        # Si pasó la validación, lo agregamos a válidos
        valid_logs.append(log)

    # Guardar los logs válidos en la base de datos
    saved_count = 0
    if valid_logs:
        saved_count = crud.save_logs(db, valid_logs)

    # 3) Construir la respuesta
    result = PostLogsResult(
        saved=saved_count,
        invalid=len(invalid_logs_info),
        invalid_logs=invalid_logs_info or None,

    )
    return result

# ------------------------
# GET /logs 
# ------------------------
@app.get("/api/v1/logs", response_model=List[LogOutput])
def get_logs(
    service: Optional[str] = None,
    severity: Optional[str] = None,
    timestamp_start: Optional[datetime] = None,
    timestamp_end: Optional[datetime] = None,
    received_at_start: Optional[datetime] = None,
    received_at_end: Optional[datetime] = None,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    """
    Devuelve una lista de logs filtrados.
    filtros por service, severity, limit y offset,por fechas.
    """
    # Armamos los rengos de fechas por mas que todavia no los usemos
    timestamp_range = (timestamp_start, timestamp_end)
    received_range = (received_at_start, received_at_end)

    # Pedimos a crud que traiga los objetos Log desde la BD
    logs_db = crud.get_logs_filtered(
        db=db,
        service=service,
        severity=severity,
        timestamp_range=timestamp_range,
        received_range=received_range,
        limit=limit,
        offset=offset,
    )
    # Convertimos los objetos Log a LogOutput para la respuesta
    resultados: List[LogOutput] = []

    for fila in logs_db:
        # Convertir timestamp y received_at de str -> datetime (manejo robusto de 'Z')
        def _safe_fromiso(s: Optional[str]) -> Optional[datetime]:
            if s is None:
                return None
            # Python's fromisoformat doesn't accept a trailing 'Z' for UTC
            if s.endswith("Z"):
                s = s[:-1] + "+00:00"
            try:
                return datetime.fromisoformat(s)
            except Exception:
                # En caso de formato inválido, devolvemos None en lugar de romper
                return None

        ts = _safe_fromiso(fila.timestamp)
        ra = _safe_fromiso(fila.received_at)

        # conver extra de json str -> dict (si no es none)
        if fila.extra is not None:
            extra_dict = json.loads(fila.extra)
        else:
            extra_dict = None
        log_out = LogOutput(
            id=fila.id,
            timestamp=ts,
            received_at=ra,
            service=fila.service,
            severity=fila.severity,
            message=fila.message,
            extra=extra_dict,
        )
        resultados.append(log_out)
    return resultados
# ----------------------------------------