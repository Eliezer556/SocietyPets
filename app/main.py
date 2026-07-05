from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Configuracion Global
from app.core.config import settings
from app.db.session import engine, Base

# Models
from app.db.models import pets_models, users_models, adoptions_models

# Controlador de la API de mascotas
from app.api.pets_api import router as pets_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description='Backend para sistema de adopcion de mascotas.'
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pets_router, prefix=settings.API_V1_STR)

@app.get("/", tags=["Salud del sistema"])
def root_check():
    return {
        'status': 'OK',
        'project': settings.PROJECT_NAME,
        'version': settings.VERSION,
    }