from uuid import UUID
from fastapi import HTTPException, status

from typing import List
from sqlalchemy import func
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.post_schemas import (
    PostUpdate,
    PostCreate,
)
from app.database.models import Post
from app.infrastructure.api_requests import (
    get_hash,
    send_data_to_bstorage,
    delete_data_from_bstorage,
)


class PostRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_post_by_id(self, post_id: UUID) -> Post:
        result = await self.db.execute(select(Post).where(Post.id == post_id))
        post_metadata = result.scalars().first()

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
            )
        return post_metadata  # type: ignore

    async def get_post_by_hash(self, post_hash: str) -> Post | None:
        result = await self.db.execute(
            select(Post).where(Post.unique_hash == post_hash)
        )
        post = result.scalars().first()
        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
            )

        return post

    async def get_all_posts(self, offset: int, limit: int) -> List[Post]:
        stmt = select(Post).offset(offset).limit(limit)
        result = await self.db.execute(stmt)
        items = result.scalars().all()
        total = await self.db.scalar(select(func.count()).select_from(Post))
        return items, total  # type: ignore

    async def get_user_posts(self, user_id: UUID) -> List[Post]:

        result = await self.db.execute(select(Post).where(Post.author_id == user_id))
        posts = result.scalars().all()

        if not posts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No posts found for this user",
            )
        return posts  # type: ignore

    async def create_post(self, post: PostCreate, user_id: UUID) -> Post:
        hash_value = await get_hash()
        object_name = f"posts/{hash_value}.txt"
        new_post = Post(
            title=post.title,
            object_key=object_name,
            author_id=user_id,
            unique_hash=hash_value,
        )

        await send_data_to_bstorage(data=post.content, file_name=object_name)
        self.db.add(new_post)
        await self.db.commit()
        await self.db.refresh(new_post)

        return new_post

    async def update_post(self, post_id: UUID, post_update: PostUpdate) -> Post:
        result = await self.db.execute(select(Post).where(Post.id == post_id))
        post = result.scalars().first()

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
            )

        for key, value in post_update.model_dump(exclude_unset=True).items():
            if key == "content":
                await send_data_to_bstorage(data=value, file_name=post.object_key)
            else:
                setattr(post, key, value)

        await self.db.commit()
        await self.db.refresh(post)

        return post

    async def delete_post(self, post_id: UUID) -> dict:
        result = await self.db.execute(select(Post).where(Post.id == post_id))
        post = result.scalars().first()

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
            )

        await delete_data_from_bstorage(file_name=post.object_key)
        await self.db.delete(post)
        await self.db.commit()

        return {"message": "Post has been deleted"}
