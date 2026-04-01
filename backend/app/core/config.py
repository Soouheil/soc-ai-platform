from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://soc_ai_user:soc_ai_password@postgres:5432/soc_ai_db"


settings = Settings()
