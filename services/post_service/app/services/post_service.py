from uuid import UUID

from typing import List

from app.schemas.post_schemas import (
    PostUpdate,
    PostCreate,
    PostResponseShort,
    PostResponseFull,
    PaginatedPostsResponse,
)
from app.repository.post_repository import PostRepository
from app.infrastructure.api_requests import get_data_from_bstorage, safe_get_content


class PostService:
    def __init__(self, repo: PostRepository):
        self.repo = repo

    async def create_post(
        self, post_data: PostCreate, user_id: UUID
    ) -> PostResponseFull:
        post = await self.repo.create_post(post_data, user_id)
        content = await safe_get_content(file_name=post.object_key)  # type: ignore
        return PostResponseFull(
            id=post.id,  # type: ignore
            title=post.title,  # type: ignore
            content=content,  # type: ignore
            object_key=post.object_key,  # type: ignore
            unique_hash=post.unique_hash,  # type: ignore
            author_id=post.author_id,  # type: ignore
            created_at=post.created_at,  # type: ignore
            updated_at=post.updated_at,  # type: ignore
        )

    async def get_post_by_id(self, post_id: UUID) -> PostResponseShort:
        post_metadata = await self.repo.get_post_by_id(post_id)
        content = await get_data_from_bstorage(file_name=post_metadata.object_key)  # type: ignore

        return PostResponseShort(
            id=post_metadata.id,  # type: ignore
            title=post_metadata.title,  # type: ignore
            content=content,  # type: ignore
            author_id=post_metadata.author_id,  # type: ignore
            created_at=post_metadata.created_at,  # type: ignore
            updated_at=post_metadata.updated_at,  # type: ignore
        )  # type: ignore

    async def get_post_by_hash(self, post_hash: str) -> PostResponseShort | None:
        post_metadata = await self.repo.get_post_by_hash(post_hash)
        content = await get_data_from_bstorage(file_name=post_metadata.object_key)  # type: ignore

        return PostResponseShort(
            id=post_metadata.id,  # type: ignore
            title=post_metadata.title,  # type: ignore
            content=content,  # type: ignore
            author_id=post_metadata.author_id,  # type: ignore
            created_at=post_metadata.created_at,  # type: ignore
            updated_at=post_metadata.updated_at,  # type: ignore
        )  # type: ignore

    async def get_all_posts(self, offset: int, limit: int) -> PaginatedPostsResponse:
        items, total = await self.repo.get_all_posts(offset=offset, limit=limit)
        posts = []

        for item in items:  # type: ignore
            content = await get_data_from_bstorage(file_name=item.object_key)
            posts.append(
                PostResponseShort(
                    id=item.id,  # type: ignore
                    title=item.title,  # type: ignore
                    content=content,  # type: ignore
                    author_id=item.author_id,  # type: ignore
                    created_at=item.created_at,  # type: ignore
                    updated_at=item.updated_at,  # type: ignore
                )  # type: ignore
            )
        return PaginatedPostsResponse(
            items=posts, limit=limit, offset=offset, total=total  # type: ignore
        )

    async def get_user_posts(self, user_id: UUID) -> List[PostResponseShort]:
        result = await self.repo.get_user_posts(user_id)  # type: ignore
        response = []
        for posts in result:
            content = await get_data_from_bstorage(file_name=posts.object_key)
            response.append(
                PostResponseShort(
                    id=posts.id,  # type: ignore
                    title=posts.title,  # type: ignore
                    content=content,  # type: ignore
                    author_id=posts.author_id,  # type: ignore
                    created_at=posts.created_at,  # type: ignore
                    updated_at=posts.updated_at,  # type: ignore
                )  # type: ignore
            )
        return response

    async def update_post(
        self, post_id: UUID, post_update: PostUpdate
    ) -> PostResponseShort:
        result = await self.repo.update_post(post_id, post_update)
        content = await safe_get_content(object_key=result.object_key)
        return PostResponseShort(
            id=result.id,  # type: ignore
            title=result.title,  # type: ignore
            content=content,  # type: ignore
            author_id=result.author_id,  # type: ignore
            created_at=result.created_at,  # type: ignore
            updated_at=result.updated_at,  # type: ignore
        )

    async def delete_post(self, post_id: UUID) -> dict:
        return await self.repo.delete_post(post_id)
