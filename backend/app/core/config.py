from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    kpx_api_key: str = ""
    weather_api_key: str = ""


settings = Settings()
