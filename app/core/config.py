from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Pets Society API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    DATABASE_URL: str = "postgresql://postgres:123@localhost:5432/pet_society_test"
    
    # Seguridad (Próximo paso para tus sesiones de usuario y administrador)
    SECRET_KEY: str = "CAMBIA_ESTO_POR_UNA_CADENA_ULTRA_SECRETA_Y_LARGA_EN_PRODUCCION"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # Las sesiones durarán 24 horas

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
    