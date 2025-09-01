from fastapi import APIRouter, Depends

from app.services.s3_service import S3Service
from app.dependencies import get_s3_service


router = APIRouter()


@router.post("/upload_text")
async def upload_text(
    text: str, file_name: str, service: S3Service = Depends(get_s3_service)
):
    await service.upload_text(file_obj=text, file_name=file_name)


@router.post("/upload_file")
async def upload_file(
    file_obj, file_name: str, service: S3Service = Depends(get_s3_service)
):
    await service.upload_file(file_obj=file_obj, file_name=file_name)


@router.get("/get_file/{file_name:path}")
async def read_file(file_name: str, service: S3Service = Depends(get_s3_service)):

    return await service.read_file(file_name=file_name)


@router.get("/download_file/{file_name:path}")
async def download_file(file_name: str, service: S3Service = Depends(get_s3_service)):
    return await service.download_file(file_name=file_name)


@router.delete("/delete_file/{file_name:path}")
async def delete_file(file_name: str, service: S3Service = Depends(get_s3_service)):
    await service.delete_file(file_name=file_name)


@router.get("/get_all_files")
async def get_all_files(service: S3Service = Depends(get_s3_service)):
    return await service.get_all_files()
