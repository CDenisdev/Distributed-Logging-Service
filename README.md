# 🛰️ Distributed Logging Service  
Sistema de Logging Distribuido — Proyecto Backend con FastAPI

Este proyecto implementa un **servidor centralizado de logs** capaz de recibir, validar y almacenar los registros enviados por múltiples microservicios simulados.  
Fue desarrollado siguiendo buenas prácticas de arquitectura, modularización y manejo de datos.

---

## 🚀 Tecnologías utilizadas

- **Python 3.10+**
- **FastAPI** (Framework principal)
- **SQLAlchemy** (ORM)
- **SQLite** (Base de datos)
- **Pydantic** (Validación de datos)
- **Uvicorn** (Servidor ASGI)
- **Requests** (Clientes simulados)

---

## 📌 Objetivo del proyecto

El sistema permite que distintos servicios (auth, payments, orders, inventory, notifications, etc.) envíen sus logs al servidor mediante solicitudes HTTP.  
El servidor:
1. **Valida el token** del servicio emisor.  
2. **Valida cada log** según estructura y severidad.  
3. **Guarda los logs válidos** en una base de datos.  
4. **Permite consultar logs** mediante filtros avanzados.

---

## 🧰 Estructura del proyecto
distributed-logging-service/
│
├── main.py # Endpoints principales (POST/GET logs)
├── auth.py # Validación de tokens
├── crud.py # Lógica de acceso a datos
├── models.py # Modelo ORM de la tabla logs
├── schemas.py # Validación y modelos Pydantic
├── database.py # Configuración ORM / sesiones
├── config.py # Variables de configuración
│
├── services/ # Scripts simulados que envían logs
│ └── auth_service.py
│ └── payment_service.py
│ └── etc...
│
└── README.md




