import aioboto3
from typing import AsyncGenerator
from fastapi import Depends

from app.config import s3_config
from app.repository.blob_repository import BlobRepository
from app.services.s3_service import S3Service


async def get_s3_client() -> AsyncGenerator:
    session = aioboto3.Session()
    async with session.client(
        service_name="s3",
        endpoint_url=s3_config.ENDPOINT_URL,
        aws_access_key_id=s3_config.AWS_ACCES_KEY_ID,
        aws_secret_access_key=s3_config.AWS_SECRET_ACCESS_KEY,
    ) as s3_client:  # type: ignore
        yield s3_client


async def get_s3_repository(client=Depends(get_s3_client)):
    return BlobRepository(client)


async def get_s3_service(repo: BlobRepository = Depends(get_s3_repository)):
    return S3Service(repo)
