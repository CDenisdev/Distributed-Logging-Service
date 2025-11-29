from pathlib import Path  # Path sirve para manejar rutas de archivos

# Directorio base del proyecto (la carpeta donde esta este archivo)
BASE_DIR = Path(__file__).resolve().parent 

#URL de la base de datos SQLite (archivo logs.db en la raiz del proyecto)
DATABASE_URL = f"sqlite:///{BASE_DIR / 'logs.db'}"

