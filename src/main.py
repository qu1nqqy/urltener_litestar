from litestar import Litestar, get
from litestar.logging import LoggingConfig
from litestar.openapi import OpenAPIConfig

from src.handlers import Api

logging_config = LoggingConfig(
    root={"level": "INFO", "handlers": ["queue_listener"]},
    formatters={
        "standard": {"format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"},
    },
    log_exceptions="always",
)

@get("/")
async def ping() -> str:
	return "pong"

app: Litestar = Litestar(
	[ping, Api],
	openapi_config=OpenAPIConfig(
		title="Example",
		version="0.0.1",
		path="/docs",
		root_schema_site="swagger",
	),
	logging_config=logging_config,
)
