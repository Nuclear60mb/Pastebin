from pydantic_settings import BaseSettings, SettingsConfigDict


class S3Config(BaseSettings):
    ENDPOINT_URL: str
    AWS_ACCES_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    BUCKET_NAME: str
    REGION_NAME: str

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


s3_config = S3Config()  # type: ignore
