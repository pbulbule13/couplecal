from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "CoupleCal Image-to-Calendar Service"
    VERSION: str = "1.0.0"

    # Google Gemini Vision Configuration (Primary)
    GOOGLE_API_KEY: str
    GOOGLE_MODEL: str = "gemini-2.0-flash-exp"

    # EURI Vision Configuration (Fallback 1)
    EURON_API_KEY: str
    EURON_API_BASE: str
    EURON_MODEL: str = "gpt-4.1-nano"

    # OpenAI Vision Configuration (Fallback 2)
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o"

    # Calendar Service
    CALENDAR_SERVICE_URL: str

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8003

    # JWT Configuration
    SECRET_KEY: str
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
