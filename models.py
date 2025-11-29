from sqlalchemy import Column, Integer, String, Text #Importar tipos de columnas
from database import Base      #Importar la base de modelos

class Log(Base):             #Modelo de la tabla logs
    __tablename__ = "logs"   #Nombre de la tabla en la base de datos

    id = Column(Integer, primary_key=True, index=True)           #Clave primaria autoincremental
    timestamp = Column(String, nullable=False)                   # ISO 8601 cuando se genero el log
    received_at = Column(String, nullable=True)                 # ISO 8601 cuando el servidor recibe
    service = Column(String, nullable=False, index=True)        #Nombre del servicio
    severity = Column(String, nullable=False, index=True)       #Nivel de severidad
    message = Column(Text, nullable=False)                       #Mensaje del log   
    extra = Column(Text, nullable=True)                          # JSON como string