from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_ignore_empty=True, extra="ignore"
    )
    
    mcp_server_name: str = "enterprise-mcp-server"
    log_level: str = "INFO"
    environment: str = "development"
    mcp_transport: str = "stdio"
    port: int = 8000

def get_settings() -> Settings:
    return Settings()
