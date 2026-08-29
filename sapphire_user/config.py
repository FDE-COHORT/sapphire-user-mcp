from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # MCP server bind address and port
    host: str = "0.0.0.0"
    port: int = 8001

    # Sapphire User Profile API base URL
    user_profile_api_base_url: str = "http://localhost:8091"

    # Sapphire Partner Service API base URL
    partner_service_api_base_url: str = "http://localhost:8085"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
