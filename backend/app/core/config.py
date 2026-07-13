from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "TeluguMatrimony"
    SECRET_KEY: str = "CHANGE_ME"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7
    DATABASE_URL: str = "postgresql+psycopg2://postgres:password@db:5432/telugumatrimony"
    RAZORPAY_KEY_ID: str = ""
    RAZORPAY_KEY_SECRET: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
