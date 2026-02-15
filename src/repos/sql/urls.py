from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.models import Url
from src.schemas.dtos import UrlDTO

async def _already_exists(data: UrlDTO, session: AsyncSession) -> UrlDTO | None:
	stmt = select(Url).where(Url.url == data.url)

	result = await session.execute(stmt)

	if result is None:
		return None

	row = result.scalar_one_or_none()

	if row is None:
		return None

	return UrlDTO(
		id=row.id,
		key=row.key,
		url=row.url,
		created_at=row.created_at,
	)



async def create(data: UrlDTO, session: AsyncSession) -> UrlDTO:
	object = await _already_exists(data, session)

	print("OBJECT", object)

	if object is not None:
		return object


	result = Url(
		key=data.key,
		url=data.url,
	)

	session.add(result)
	await session.commit()
	await session.refresh(result)


	return UrlDTO(
		id=result.id,
		key=result.key,
		url=result.url,
		created_at=result.created_at,
	)


async def get_by_slug(slug: str, session: AsyncSession) -> UrlDTO | None:
	stmt = select(Url).where(Url.key == slug)

	result = await session.execute(stmt)

	if result is None:
		return None

	row = result.scalar_one_or_none()

	if row is None:
		return None

	return UrlDTO(
		id=row.id,
		key=row.key,
		url=row.url,
		created_at=row.created_at,
	)
