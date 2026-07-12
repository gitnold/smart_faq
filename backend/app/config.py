from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Smart Grammar FAQ Assistant"
    debug: bool = True
    whisper_model: str = "tiny"
    openai_api_key: str = ""
    whatsapp_api_token: str = ""
    whatsapp_phone_number_id: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
