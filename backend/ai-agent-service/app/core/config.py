from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "CoupleCal AI Agent Service"
    VERSION: str = "1.0.0"

    # Calendar Service
    CALENDAR_SERVICE_URL: str

    # LLM API Keys - Priority: EURI -> DeepSeek -> Gemini -> OpenAI
    # Euron AI (Primary)
    EURON_API_KEY: str = ""
    EURON_API_BASE: str = "https://api.euron.one/api/v1/euri"
    EURON_MODEL: str = "gpt-4.1-nano"

    # DeepSeek (Fallback 1)
    DEEPSEEK_API_KEY: str = ""
    DEEPSEEK_API_BASE: str = "https://api.deepseek.com/v1"
    DEEPSEEK_MODEL: str = "deepseek-chat"

    # Google Gemini (Fallback 2 + Image Processing)
    GOOGLE_API_KEY: str = ""
    GOOGLE_MODEL: str = "gemini-2.0-flash-exp"

    # OpenAI (Fallback 3)
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4"

    # Anthropic (Optional)
    ANTHROPIC_API_KEY: str = ""

    # ElevenLabs Voice
    ELEVENLABS_API_KEY: str = ""
    ELEVENLABS_VOICE_ID: str = ""

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8002

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
