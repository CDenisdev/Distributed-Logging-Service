from typing import Optional
from fastapi import HTTPException


# Mapeo de token -> nombre del servicio
VALID_TOKENS = {
    "token-auth-123": "auth-service",
    "token-pay-456": "payment-service",
    "token-order-789": "order-service",
    "token-inv-321": "inventory-service",
    "token-notif-654": "notification-service",
}

# Funcion principal, se usara en endpoints que reciben logs 
def validate_token(authorization_header: Optional[str]) -> str:
    """
    Valida el header Authorization con formato `Token <valor>`.
    Devuelve el nombre del servicio asociado al token.
    Lanza HTTPException 401 si el token es inválido o falta.
    """
    if authorization_header is None:
        raise HTTPException(status_code=401, detail={"error": "Quién sos, bro?"})

    # Se espera algo como: "Token abc123"
    parts = authorization_header.split()

    if len(parts) != 2 or parts[0] != "Token":
        raise HTTPException(status_code=401, detail={"error": "Quién sos, bro?"})

    token = parts[1]

    if token not in VALID_TOKENS:
        raise HTTPException(status_code=401, detail={"error": "Quién sos, bro?"})

    service_name = VALID_TOKENS[token]
    return service_name






















































