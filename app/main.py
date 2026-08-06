from fastapi import FastAPI

from app.config import settings
from app.database import Base, engine
from app.routers import tasks

# Crea las tablas si no existen (para proyectos simples; en producción usa Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.include_router(tasks.router)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "app": settings.app_name, "Url-Render": "https://fastapi-tasks-e21y.onrender.com", "Url-Repositorio": "https://github.com/ErickJimenez92/FastApi-Eric_Jimenez.git"}

@app.get("/info", tags=["Info"])
def info():
    return {
        "mensaje": "API desarrollada por Erick Jiménez"
    }