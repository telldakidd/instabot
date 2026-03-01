from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "AgencyForge API"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str = "postgresql://agencyforge:agencyforge@db:5432/agencyforge"

    # Redis
    REDIS_URL: str = "redis://redis:6379/0"

    # Auth
    SECRET_KEY: str = "change-me-in-production-use-a-random-64-char-string"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # LLM
    ANTHROPIC_API_KEY: str = ""
    LLM_MODEL: str = "claude-sonnet-4-20250514"
    LLM_TEMPERATURE: float = 0.7

    class Config:
        env_file = ".env"


settings = Settings()
