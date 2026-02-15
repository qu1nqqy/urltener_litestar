from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from src.core.config import cfg

engine = create_async_engine(
	url=cfg.database.database_url,
	echo=cfg.database.echo,
)

async_session_maker = async_sessionmaker(
	engine,

)
