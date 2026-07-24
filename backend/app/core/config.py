from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Enterprise Knowledge Assistant"
    app_version: str = "1.0.0"
    environment: str = "development"

    host: str = "127.0.0.1"
    port: int = 8000

    google_cloud_project: str = ""
    google_cloud_location: str = "asia-south1"

    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    google_cloud_project: str
    google_cloud_location: str = "asia-south1"

    gemini_model: str = "gemini-2.5-flash"
    embedding_model: str = "gemini-embedding-001"


settings = Settings()
