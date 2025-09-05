from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_NAME:str
    DB_USERNAME:str
    DB_PASSWORD:str
    SECRET_KEY:str
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache
def get_settings():
    return Settings()