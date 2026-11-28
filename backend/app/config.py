from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CRVC Student Intelligence"
    environment: str = "development"
    secret_key: str = "CHANGE-ME"
    database_url: str = "sqlite:///./crvc_student_intelligence.db"
    allowed_origins: str = "http://127.0.0.1:8000,http://localhost:8000"
    google_client_id: str = ""
    google_client_secret: str = ""
    google_redirect_uri: str = "http://127.0.0.1:8000/auth/google/callback"
    google_allowed_domain: str = "cvc.ac.th"
    llm_provider: str = "mock"
    llm_api_key: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
