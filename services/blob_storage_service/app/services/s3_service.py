

from app.repository.blob_repository import BlobRepository


class S3Service:
    def __init__(self, repo: BlobRepository):
        self.repo = repo

    async def read_file(self, file_name: str) -> str:
        data = await self.repo.get_file(file_name)
        return data.decode("utf-8")

    async def upload_text(self, file_obj, file_name: str) -> None:
        return await self.repo.upload_text(file_obj, file_name)

    async def upload_file(self, file_obj, file_name: str) -> None:
        return await self.repo.upload_file(file_obj, file_name)

    async def download_file(self, file_name: str) -> str:
        file_url = await self.repo.generate_presigned_url(file_name)
        return file_url
    
    async def delete_file(self, file_name: str) -> None:
        return await self.repo.delete_file(file_name)
    
    async def get_all_files(self) -> None:
        return await self.repo.get_all_files() # type: ignore