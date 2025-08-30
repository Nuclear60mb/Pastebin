from app.config import s3_config


class BlobRepository:
    def __init__(self, client):
        self.bucket_name = s3_config.BUCKET_NAME
        self.client = client

    async def upload_text(
        self, file_obj, file_name: str
    ) -> None:
        await self.client.put_object(
            Bucket=self.bucket_name,
            Key=file_name,
            Body=file_obj,
        )

    async def upload_file(
        self, file_obj, file_name: str) -> None:
        await self.client.upload_file(
            Bucket=self.bucket_name,
            Key=file_name,
            Body=file_obj,
        )

    async def get_file(self, file_name: str,) -> bytes:
        response = await self.client.get_object(
            Bucket=self.bucket_name,
            Key=file_name,
        )
        data = await response["Body"].read()
        return data

    async def delete_file(self, file_name: str) -> None:
        await self.client.delete_object(
            Bucket=self.bucket_name,
            Key=file_name,
        )

    async def get_all_files(
        self, prefix: str = "") -> list[str]:
        paginator = self.client.get_paginator("list_objects_v2")
        files = []
        async for page in paginator.paginate(Bucket=self.bucket_name, Prefix=prefix):
            for item in page.get("Contents", []):
                files.append(item["Key"])
        return files

    async def generate_presigned_url(
        self, file_name: str, expiration: int = 3600) -> str:
        url = await self.client.generate_presigned_url(
            ClientMethod="get_object",
            Params={
                "Bucket": self.bucket_name,
                "Key": file_name,
            },
            ExpiresIn=expiration,
        )
        return url
