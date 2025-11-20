from dotenv import load_dotenv
from pydantic_settings import BaseSettings
import os

load_dotenv(override=False)


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_prefix = ""  


settings = Settings()

# print(
#     settings.DATABASE_URL,
#     settings.JWT_SECRET,
#     settings.JWT_ALGORITHM,
#     settings.ACCESS_TOKEN_EXPIRE_MINUTES
# )