try:
    from pydantic_settings import BaseSettings
    from pydantic import AnyHttpUrl
except Exception:
    # Pydantic v2 changed import locations; fallback to simple os env
    from pydantic import AnyHttpUrl
    import os
    class BaseSettings:
        def __init__(self):
            pass

class Settings(BaseSettings):
    SUPABASE_URL: AnyHttpUrl | None = None
    SUPABASE_KEY: str | None = None
    SUPABASE_JWKS_URL: str | None = None
    SUPABASE_AUD: str | None = None
    GROQ_KEY: str | None = None
    COHERE_KEY: str | None = None
    DATABASE_URL: str | None = None
    AI_DAILY_REQUEST_LIMIT: int = 100

    class Config:
        env_file = ".env"
        
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Load from environment variables if not set
        import os
        if not self.SUPABASE_URL:
            self.SUPABASE_URL = os.getenv("SUPABASE_URL")
        if not self.SUPABASE_KEY:
            self.SUPABASE_KEY = os.getenv("SUPABASE_KEY")

settings = Settings()
