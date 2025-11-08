from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    api_key: Optional[str] = None
    tempmail_api_base_url: str = "https://tempmailapi.com/api"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

