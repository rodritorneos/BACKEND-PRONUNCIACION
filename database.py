from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Configuración de la base de datos PostgreSQL con SSL
DATABASE_URL = "postgresql://pronunciacion_db_h116_user:OXEIk3CQDEfJZm26GzDaup33ipgwFkY6@dpg-d4qefhh5pdvs738mkef0-a.oregon-postgres.render.com/pronunciacion_db_h116?sslmode=require"

# Crear motor de base de datos
engine = create_engine(DATABASE_URL)

# Crear sesión local
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base declarativa para los modelos
Base = declarative_base()

# Dependencia para obtener la sesión de la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
