from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Configuración de la base de datos PostgreSQL con SSL
DATABASE_URL = "postgresql://pronunciacion_db_user:r9ufWrzCt7LQEtVy1VoTdNoycpSqvtoM@dpg-d437brhr0fns73enfhqg-a.oregon-postgres.render.com/pronunciacion_db?sslmode=require"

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
