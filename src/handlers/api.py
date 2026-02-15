from litestar import Controller, Response, get, post, status_codes
from litestar.di import Provide
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.utils.keys import generate_key
from src.deps.db import get_db
from src.repos.sql import urls as urls_repo
from src.schemas.dtos import UrlDTO


class Api(Controller):
	path = "/api/v1/"
	dependencies = {"database_dep": Provide(get_db)}

	@post(path="/")
	async def create_short_url(self, url: str, database_dep: AsyncSession) -> str:
		key = await generate_key()
		result = await urls_repo.create(UrlDTO(key=key, url=url), database_dep)

		return str(result.key)

	@get(path="/{slug: str}")
	async def get_short_url(self, slug: str, database_dep: AsyncSession) -> Response:
		result = await urls_repo.get_by_slug(slug, database_dep)

		return Response(
			content=result.url,
			status_code=status_codes.HTTP_307_TEMPORARY_REDIRECT,
		)