from pathlib import Path
from typing import Annotated

from pydantic import BaseModel, Field, PositiveInt, PostgresDsn, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parent.parent.parent / ".env"
MIN_PORT_NUMBER = 1024
MAX_PORT_NUMBER = 49151

Port = Annotated[int, Field(ge=MIN_PORT_NUMBER, le=MAX_PORT_NUMBER)]


class JWTSettings(BaseModel):
    secret_key: SecretStr
    algorithm: str
    access_token_expire_minutes: PositiveInt
    refresh_token_expire_days: PositiveInt


class DatabaseSettings(BaseModel):
    host: str
    port: Port
    name: str
    username: str
    password: SecretStr

    @property
    def url(self) -> str:
        url = PostgresDsn.build(
            scheme="postgresql+asyncpg",
            host=self.host,
            port=self.port,
            path=self.name,
            username=self.username,
            password=self.password.get_secret_value(),
        )
        return str(url)


class Settings(BaseSettings):
    api_prefix: str
    jwt: JWTSettings
    db: DatabaseSettings

    model_config = SettingsConfigDict(
        env_file=ENV_FILE, extra="ignore", env_nested_delimiter="__"
    )


settings = Settings()  # pyright: ignore[reportCallIssue]
