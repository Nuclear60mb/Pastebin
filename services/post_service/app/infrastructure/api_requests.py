import httpx
import asyncio
from uuid import UUID

from app.core.config import VALIDATE_TOKEN_URL, HASH_SERVICE_URL


async def validate_token(token: str) -> str:
    headers = {"Authorization": f"Bearer {token}"}
    async with httpx.AsyncClient() as client:
        response = await client.post(VALIDATE_TOKEN_URL, headers=headers)
        response.raise_for_status()
        data = response.json()
        return UUID(data)  # type: ignore


async def get_hash():
    async with httpx.AsyncClient() as client:
        response = await client.get(HASH_SERVICE_URL)
        response.raise_for_status()
        return response.json()["hash"]


async def send_data_to_bstorage(data: str, file_name: str):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://blob_storage_service:8000/blob/upload_text",
            params={"text": data, "file_name": file_name},
        )
        response.raise_for_status()
        return response.json()


async def get_data_from_bstorage(file_name: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://blob_storage_service:8000/blob/get_file/{file_name}"
        )
        response.raise_for_status()
        return response.content


async def delete_data_from_bstorage(file_name: str):
    async with httpx.AsyncClient() as client:
        response = await client.delete(
            f"http://blob_storage_service:8000/blob/delete_file/{file_name}"
        )
        response.raise_for_status()
        return response.json()


async def safe_get_content(object_key, retries=3, delay=0.5):
    for _ in range(retries):
        try:
            return await get_data_from_bstorage(file_name=object_key)
        except Exception:
            await asyncio.sleep(delay)
