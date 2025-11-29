from sqlalchemy import create_engine  #crear el motor de la base de datos
from sqlalchemy.orm import sessionmaker, declarative_base #crear sesiones y base de modelos
from config import DATABASE_URL  #importar la URL de la base de datos

# Crear el motor de la base de datos (conexion)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} 
)

# configuracion de la sesion de la base de datos
SessionLocal = sessionmaker(
    autocommit=False,  #no hacer commit automatico
    autoflush=False,  #no hacer flush automatico, flush es enviar cambios pendientes
    bind=engine,  #usar este motor, en nuestro caso SQLite
)

#Base de la que heredaran todos los modelos (Logs, etc.)
Base = declarative_base()  

# Dependencia para obtener una sesion de la base de datos
def get_db():
    """
    Dependencia para obtener una sesion de la base de datos 
    Se usa en los endpoints
    """
    db = SessionLocal()
    try:
        yield db   #devolver la sesion
    finally:
        db.close()  #cerrar la sesion