from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Base de données
    database_url: str

    # JWT Configuration
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 60

    # Upload de fichiers
    upload_dir: str = "./uploads"
    max_file_size_mb: int = 50

    # Serveur
    debug: bool = True
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"  # Ignore les variables extra dans .env
    )

    @field_validator('jwt_secret_key')
    def validate_jwt_secret_key(cls, v: str) -> str:
        """Valide que JWT_SECRET_KEY est sécurisé."""
        if v == "change-this-secret-key" or v == "secret" or len(v) < 32:
            raise ValueError(
                "JWT_SECRET_KEY doit être une clé sécurisée de 32+ caractères. "
                "Générez-en une avec: python -c \"import secrets; print(secrets.token_hex(32))\""
            )
        return v


settings = Settings()
